"""Permission management for different subscription tiers."""

from typing import Dict, Any, List
from subscription_config import SubscriptionConfig


class PermissionManager:
    """Manages permissions based on subscription tiers."""
    
    PERMISSION_RULES = {
        "add_users": {
            "cm-basic": lambda users: len(users) < 5,
            "cm-pro": lambda users: len(users) < 20,
            "cm-enterprise": lambda users: True
        },
        "api_access": {
            "cm-basic": False,
            "cm-pro": True,
            "cm-enterprise": True
        },
        "custom_reports": {
            "cm-basic": False,
            "cm-pro": True,
            "cm-enterprise": True
        },
        "priority_support": {
            "cm-basic": False,
            "cm-pro": True,
            "cm-enterprise": True
        },
        "advanced_analytics": {
            "cm-basic": False,
            "cm-pro": False,
            "cm-enterprise": True
        }
    }
    
    def check_permission(self, account_data: Dict[str, Any], action: str) -> Dict[str, Any]:
        """Check if account has permission for a specific action."""
        plan = account_data.get("subscription", {}).get("plan", "").lower()
        users = account_data.get("users", [])
        
        rule = self.PERMISSION_RULES.get(action, {}).get(plan)
        
        if callable(rule):
            has_permission = rule(users)
        else:
            has_permission = bool(rule)
        
        return {
            "has_permission": has_permission,
            "action": action,
            "current_plan": plan,
            "reason": self._get_permission_reason(action, plan, has_permission, users)
        }
    
    def _get_permission_reason(self, action: str, plan: str, has_permission: bool, users: List) -> str:
        """Generate human-readable reason for permission status."""
        tier = SubscriptionConfig.get_tier(plan)
        
        if has_permission:
            if action == "add_users":
                user_count = len(users)
                if tier and tier.is_unlimited_users:
                    return "Your Enterprise plan includes unlimited users."
                else:
                    limit = tier.user_limit if tier else 0
                    remaining = limit - user_count
                    return f"You have {remaining} user slot(s) available on your {tier.name if tier else plan} plan."
            return f"This feature is included in your {plan} subscription."
        else:
            if action == "add_users":
                return f"You've reached the user limit for your {plan} plan. Consider upgrading to add more users."
            return f"This feature is not available on your {plan} plan. Consider upgrading to access it."