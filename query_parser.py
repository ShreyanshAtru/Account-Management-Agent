"""Query parsing and intent identification."""

import re
from typing import Dict, Any, Optional


class QueryParser:
    """Parses user queries to identify intent and extract information."""
    
    UPGRADE_KEYWORDS = ["upgrade", "switch to", "change to", "move to", "want pro", "want enterprise"]
    DOWNGRADE_KEYWORDS = ["downgrade", "switch to basic"]
    PERMISSION_KEYWORDS = ["can i", "am i able", "do i have permission", "allowed to", "able to"]
    USER_KEYWORDS = ["add user", "new user", "invite user", "user limit", "how many users"]
    INFO_KEYWORDS = ["what plan", "current plan", "subscription", "tier", "what features", "plan includes"]
    
    def extract_account_id(self, query: str) -> Optional[str]:
        """Extract account ID from query."""
        match = re.search(r"ACC-\d+", query, re.IGNORECASE)
        return match.group(0).upper() if match else None
    
    def identify_intent(self, query: str) -> Dict[str, Any]:
        """Identify the intent of the user query."""
        query_lower = query.lower()
        
        intent = {"type": "general", "details": {}}
        
        # Check for subscription change intent
        if self._has_keywords(query_lower, self.UPGRADE_KEYWORDS):
            intent["type"] = "subscription_change"
            intent["details"]["change_type"] = "upgrade"
            intent["details"]["target_plan"] = self._extract_target_plan(query_lower)
            return intent
        
        if self._has_keywords(query_lower, self.DOWNGRADE_KEYWORDS):
            intent["type"] = "subscription_change"
            intent["details"]["change_type"] = "downgrade"
            intent["details"]["target_plan"] = self._extract_target_plan(query_lower)
            return intent
        
        # Check for permission verification
        if self._has_keywords(query_lower, self.PERMISSION_KEYWORDS):
            intent["type"] = "permission_check"
            intent["details"]["action"] = self._extract_permission_action(query_lower)
            return intent
        
        # Check for user management
        if self._has_keywords(query_lower, self.USER_KEYWORDS):
            intent["type"] = "user_management"
            return intent
        
        # Check for subscription info
        if self._has_keywords(query_lower, self.INFO_KEYWORDS):
            intent["type"] = "subscription_info"
            return intent
        
        return intent
    
    def _has_keywords(self, query: str, keywords: list) -> bool:
        """Check if query contains any of the specified keywords."""
        return any(keyword in query for keyword in keywords)
    
    def _extract_target_plan(self, query: str) -> Optional[str]:
        """Extract target subscription plan from query."""
        for plan in ["enterprise", "pro", "basic"]:
            if plan in query:
                return f"cm-{plan}"
        return None
    
    def _extract_permission_action(self, query: str) -> str:
        """Extract the action being asked about in permission queries."""
        if "add user" in query or "invite" in query or "more users" in query:
            return "add_users"
        elif "api" in query:
            return "api_access"
        elif "report" in query:
            return "custom_reports"
        return "unknown"