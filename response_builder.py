"""Response building utilities for different query types."""

from typing import Dict, Any, List
from subscription_config import SubscriptionConfig


class ResponseBuilder:
    """Builds formatted responses for different types of queries."""
    
    def build_permission_response(self, permission_result: Dict[str, Any], action: str) -> str:
        """Build response for permission check queries."""
        current_plan = permission_result["current_plan"]
        tier_info = SubscriptionConfig.get_tier(current_plan)
        
        if permission_result["has_permission"]:
            response = f"Yes, you can {action.replace('_', ' ')}! {permission_result['reason']}\n\n"
            
            if action == "add_users":
                response += self._get_add_user_instructions()
        else:
            response = f"Unfortunately, {action.replace('_', ' ')} is not available on your current {tier_info.name if tier_info else current_plan} plan. "
            response += f"{permission_result['reason']}\n\n"
            response += self._get_upgrade_suggestion(current_plan, action)
        
        return response
    
    def build_user_management_response(self, account_data: Dict[str, Any]) -> str:
        """Build response for user management queries."""
        plan = account_data.get("subscription", {}).get("plan", "unknown").lower()
        users = account_data.get("users", [])
        current_user_count = len(users)
        
        tier_info = SubscriptionConfig.get_tier(plan)
        if not tier_info:
            return "I'm having trouble retrieving your subscription information."
        
        if tier_info.is_unlimited_users:
            available_slots = "unlimited"
            slots_text = "unlimited user slots"
        else:
            available_slots = max(0, tier_info.user_limit - current_user_count)
            slots_text = f"{available_slots} available user slot(s)"
        
        response = f"""
I can help you with user management for your account.

**Current Subscription:** {tier_info.name}
**Current Users:** {current_user_count}
**User Limit:** {tier_info.user_limit if not tier_info.is_unlimited_users else 'Unlimited'}
**Available Slots:** {slots_text}

{self._get_add_user_instructions()}
"""
        
        if available_slots == 0 and not tier_info.is_unlimited_users:
            response += (
                "⚠️ **Note:** You've reached your user limit. "
                "To add more users, you'll need to either:\n"
                "- Remove existing users, or\n"
                "- Upgrade to a higher tier plan\n\n"
                "Would you like information about upgrading your subscription?"
            )
        
        return response
    
    def build_subscription_info_response(self, account_data: Dict[str, Any]) -> str:
        """Build response for subscription information queries."""
        subscription = account_data.get("subscription", {})
        plan = subscription.get("plan", "unknown").lower()
        status = subscription.get("status", "unknown")
        
        tier_info = SubscriptionConfig.get_tier(plan)
        if not tier_info:
            return "I'm having trouble retrieving your subscription information."
        
        response = f"""
**Your Current Subscription Details:**

**Plan:** {tier_info.name}
**Status:** {status.capitalize()}
**Monthly Price:** ${tier_info.price}
**User Limit:** {tier_info.user_limit if not tier_info.is_unlimited_users else 'Unlimited'}

**Included Features:**
"""
        
        for feature in tier_info.features:
            response += f"  ✓ {feature}\n"
        
        response += "\n"
        response += self._get_upgrade_info(plan)
        response += "\nWould you like more information about any of these features or plans?"
        
        return response
    
    def _get_add_user_instructions(self) -> str:
        """Get instructions for adding users."""
        return """**To add new users:**
1. Log in to the customer portal at portal.techsolutions.example.com
2. Navigate to Admin > User Management > Add User
3. Enter the email addresses for new users
4. Select appropriate roles (Admin, Operator, Auditor, or Viewer)
5. Customize permissions if needed
6. Click 'Send Invitation'

"""
    
    def _get_upgrade_suggestion(self, current_plan: str, action: str) -> str:
        """Get upgrade suggestion based on current plan and desired action."""
        if current_plan == "cm-basic":
            return "This feature is available with our CM-Pro and CM-Enterprise plans. Would you like to learn more about upgrading?"
        elif current_plan == "cm-pro" and action == "advanced_analytics":
            return "This feature is exclusive to our CM-Enterprise plan. Would you like to learn more about Enterprise features?"
        return "Consider upgrading to access this feature."
    
    def _get_upgrade_info(self, plan: str) -> str:
        """Get upgrade information based on current plan."""
        if plan == "cm-basic":
            return """
💡 **Consider upgrading to CM-Pro for:**
  • More user slots (up to 20)
  • API access
  • Priority support
  • Custom reports"""
        elif plan == "cm-pro":
            return """
💡 **Consider upgrading to CM-Enterprise for:**
  • Unlimited users
  • 24/7 dedicated support
  • Advanced analytics
  • Custom integrations"""
        return ""