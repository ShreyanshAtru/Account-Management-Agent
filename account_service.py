"""Account data service for retrieving and managing account information."""

import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class AccountService:
    """Service for managing account data operations."""
    
    # Mock data for demonstration
    MOCK_ACCOUNTS = {
        "ACC-1234": {
            "account_id": "ACC-1234",
            "name": "TechSolutions Inc.",
            "subscription": {
                "plan": "CM-Pro",
                "status": "active",
                "start_date": "2023-01-15",
                "end_date": "2024-01-15"
            },
            "users": [
                {"id": "user1", "email": "user1@example.com", "role": "admin"},
                {"id": "user2", "email": "user2@example.com", "role": "editor"},
                {"id": "user3", "email": "user3@example.com", "role": "viewer"}
            ]
        },
        "ACC-5678": {
            "account_id": "ACC-5678",
            "name": "Innovate Corp.",
            "subscription": {
                "plan": "CM-Basic",
                "status": "active",
                "start_date": "2023-03-01",
                "end_date": "2024-03-01"
            },
            "users": [
                {"id": "userA", "email": "userA@example.com", "role": "admin"}
            ]
        }
    }
    
    async def get_account(self, account_id: str) -> Dict[str, Any]:
        """Retrieve account information by ID."""
        logger.info(f"Retrieving account info for: {account_id}")
        
        account = self.MOCK_ACCOUNTS.get(account_id)
        if not account:
            logger.warning(f"Account not found: {account_id}")
            return {"error": "account_not_found", "account_id": account_id}
        
        return account
    
    def get_user_count(self, account_data: Dict[str, Any]) -> int:
        """Get the number of users in an account."""
        return len(account_data.get("users", []))
    
    def get_current_plan(self, account_data: Dict[str, Any]) -> str:
        """Get the current subscription plan for an account."""
        return account_data.get("subscription", {}).get("plan", "unknown")
    
    def get_subscription_status(self, account_data: Dict[str, Any]) -> str:
        """Get the subscription status for an account."""
        return account_data.get("subscription", {}).get("status", "unknown")