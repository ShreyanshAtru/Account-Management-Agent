"""Subscription management and change processing."""

from typing import Dict, Any
from subscription_config import SubscriptionConfig


class SubscriptionManager:
    """Manages subscription changes and comparisons."""
    
    def process_subscription_change(
        self, 
        account_id: str, 
        current_plan: str, 
        requested_plan: str,
        account_data: Dict[str, Any]
    ) -> str:
        """Process a subscription change request."""
        current_plan_key = current_plan.lower()
        requested_plan_key = requested_plan.lower()
        
        # Validate requested plan
        if not SubscriptionConfig.get_tier(requested_plan_key):
            available_plans = ", ".join(SubscriptionConfig.get_all_tier_names())
            return (
                f"I'm sorry, but '{requested_plan}' is not a valid subscription plan. "
                f"Available plans are: {available_plans}. "
                f"Could you please clarify which plan you'd like to switch to?"
            )
        
        # Check if it's the same plan
        if current_plan_key == requested_plan_key:
            current_tier = SubscriptionConfig.get_tier(current_plan_key)
            return (
                f"You're already on the {current_tier.name} plan. "
                f"If you'd like to explore other options or modify your subscription, please let me know!"
            )
        
        current_tier = SubscriptionConfig.get_tier(current_plan_key)
        new_tier = SubscriptionConfig.get_tier(requested_plan_key)
        
        if not current_tier or not new_tier:
            return "I'm having trouble processing this subscription change. Please try again."
        
        is_upgrade = SubscriptionConfig.is_upgrade(current_plan_key, requested_plan_key)
        change_type = "upgrade" if is_upgrade else "downgrade"
        
        # Check user compatibility for downgrades
        if not is_upgrade:
            user_compatibility_msg = self._check_user_compatibility(account_data, new_tier)
            if user_compatibility_msg:
                return user_compatibility_msg
        
        return self._build_change_response(current_tier, new_tier, change_type)
    
    def _check_user_compatibility(self, account_data: Dict[str, Any], new_tier) -> str:
        """Check if current user count is compatible with new tier."""
        current_users = len(account_data.get("users", []))
        
        if not new_tier.is_unlimited_users and current_users > new_tier.user_limit:
            users_to_remove = current_users - new_tier.user_limit
            return (
                f"I notice you currently have {current_users} users on your account. "
                f"The {new_tier.name} plan supports up to {new_tier.user_limit} users. "
                f"To downgrade to this plan, you would need to remove {users_to_remove} user(s) first.\n\n"
                f"Would you like assistance with removing users, or would you prefer to consider a different plan?"
            )
        return ""
    
    def _build_change_response(self, current_tier, new_tier, change_type: str) -> str:
        """Build the response for a subscription change."""
        feature_comparison = self._build_feature_comparison(current_tier, new_tier)
        
        response = f"""
I can help you {change_type} from {current_tier.name} to {new_tier.name}.

**Current Plan:** {current_tier.name} - ${current_tier.price}/month
**New Plan:** {new_tier.name} - ${new_tier.price}/month

{feature_comparison}

**To complete this {change_type}:**
1. Log in to the customer portal at portal.techsolutions.example.com
2. Navigate to Account Settings > Subscription
3. Select '{new_tier.name}' from the available plans
4. Review the pricing and feature changes
5. Click 'Confirm Subscription Change'

"""
        
        if change_type == "upgrade":
            response += (
                "Your new features will be available immediately upon confirmation. "
                "You'll be charged a prorated amount for the remainder of your billing cycle.\n\n"
            )
        else:
            response += (
                "Your current billing cycle will remain active until the end of the period. "
                "The downgrade will take effect at the start of your next billing cycle.\n\n"
            )
        
        response += "Would you like me to provide any additional information about this change?"
        return response
    
    def _build_feature_comparison(self, current_tier, new_tier) -> str:
        """Build feature comparison between two tiers."""
        comparison = "**What's changing:**\n"
        
        current_features = set(current_tier.features)
        new_features = set(new_tier.features)
        
        added_features = new_features - current_features
        removed_features = current_features - new_features
        
        if added_features:
            comparison += "\n*New features you'll gain:*\n"
            for feature in added_features:
                comparison += f"  ✓ {feature}\n"
        
        if removed_features:
            comparison += "\n*Features you'll lose:*\n"
            for feature in removed_features:
                comparison += f"  ✗ {feature}\n"
        
        return comparison