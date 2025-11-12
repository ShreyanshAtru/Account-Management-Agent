"""Subscription configuration and tier definitions."""

from dataclasses import dataclass
from typing import List, Union
import math


@dataclass
class SubscriptionTier:
    """Represents a subscription tier with its properties."""
    name: str
    user_limit: Union[int, float]
    price: Union[float, str]
    features: List[str]
    
    @property
    def is_unlimited_users(self) -> bool:
        """Check if this tier has unlimited users."""
        return self.user_limit == math.inf


class SubscriptionConfig:
    """Configuration for all subscription tiers."""
    
    TIERS = {
        "cm-basic": SubscriptionTier(
            name="CM-Basic",
            user_limit=5,
            price=49.00,
            features=[
                "Basic monitoring",
                "Email support", 
                "Standard reports",
                "Up to 5 users"
            ]
        ),
        "cm-pro": SubscriptionTier(
            name="CM-Pro",
            user_limit=20,
            price=149.00,
            features=[
                "Advanced monitoring",
                "Priority support",
                "Custom reports",
                "API access",
                "Up to 20 users"
            ]
        ),
        "cm-enterprise": SubscriptionTier(
            name="CM-Enterprise",
            user_limit=math.inf,
            price="Custom",
            features=[
                "Enterprise monitoring",
                "24/7 dedicated support",
                "Advanced analytics",
                "Full API access",
                "Unlimited users",
                "Custom integrations",
                "SLA guarantee"
            ]
        )
    }
    
    TIER_ORDER = ["cm-basic", "cm-pro", "cm-enterprise"]
    
    @classmethod
    def get_tier(cls, tier_key: str) -> SubscriptionTier:
        """Get subscription tier by key."""
        return cls.TIERS.get(tier_key.lower())
    
    @classmethod
    def get_all_tier_names(cls) -> List[str]:
        """Get all available tier names."""
        return [tier.name for tier in cls.TIERS.values()]
    
    @classmethod
    def is_upgrade(cls, from_tier: str, to_tier: str) -> bool:
        """Check if changing from one tier to another is an upgrade."""
        try:
            from_idx = cls.TIER_ORDER.index(from_tier.lower())
            to_idx = cls.TIER_ORDER.index(to_tier.lower())
            return to_idx > from_idx
        except ValueError:
            return False