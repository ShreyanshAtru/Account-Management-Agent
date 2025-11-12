"""Account Management MCP Tools Demo (without FastMCP dependency)."""

import asyncio
from typing import Dict, Any, Optional

from account_service import AccountService
from permission_manager import PermissionManager
from query_parser import QueryParser
from response_builder import ResponseBuilder
from subscription_config import SubscriptionConfig
from subscription_manager import SubscriptionManager

# Initialize components
account_service = AccountService()
permission_manager = PermissionManager()
query_parser = QueryParser()
response_builder = ResponseBuilder()
subscription_manager = SubscriptionManager()


# MCP Tool Functions (would be decorated with @mcp.tool() in real implementation)

async def get_account_info(account_id: str) -> Dict[str, Any]:
    """Get account information including subscription details and users."""
    account_data = await account_service.get_account(account_id)
    if "error" in account_data:
        return {"error": f"Account {account_id} not found"}
    
    return {
        "account_id": account_data["account_id"],
        "subscription_plan": account_data["subscription"]["plan"],
        "subscription_status": account_data["subscription"]["status"],
        "user_count": len(account_data["users"]),
        "users": account_data["users"]
    }


async def check_permission(account_id: str, action: str) -> Dict[str, Any]:
    """Check if account has permission for a specific action."""
    account_data = await account_service.get_account(account_id)
    if "error" in account_data:
        return {"error": f"Account {account_id} not found"}
    
    permission_result = permission_manager.check_permission(account_data, action)
    return {
        "has_permission": permission_result["has_permission"],
        "reason": permission_result["reason"],
        "current_plan": permission_result["current_plan"]
    }


async def process_subscription_change(account_id: str, target_plan: str) -> str:
    """Process subscription upgrade or downgrade request."""
    account_data = await account_service.get_account(account_id)
    if "error" in account_data:
        return f"Account {account_id} not found"
    
    current_plan = account_service.get_current_plan(account_data)
    return subscription_manager.process_subscription_change(
        account_id, current_plan, target_plan, account_data
    )


async def get_user_management_info(account_id: str) -> str:
    """Get user management information including available slots and instructions."""
    account_data = await account_service.get_account(account_id)
    if "error" in account_data:
        return f"Account {account_id} not found"
    
    return response_builder.build_user_management_response(account_data)


async def compare_subscription_plans() -> Dict[str, Any]:
    """Get comparison of all available subscription plans."""
    return {
        "plans": {
            tier_key: {
                "name": tier.name,
                "price": tier.price,
                "user_limit": tier.user_limit if tier.user_limit != float('inf') else "Unlimited",
                "features": tier.features
            }
            for tier_key, tier in SubscriptionConfig.TIERS.items()
        }
    }


async def extract_account_id(query: str) -> Optional[str]:
    """Extract account ID from natural language query."""
    return query_parser.extract_account_id(query)


async def identify_query_intent(query: str) -> Dict[str, Any]:
    """Identify the intent of a customer query."""
    return query_parser.identify_intent(query)


# Demo LLM workflow using MCP tools
async def demonstrate_mcp_tools():
    """Demonstrate how LLM would use MCP tools to handle queries."""
    
    print("=== Account Management MCP Tools Demo ===\n")
    
    # Example 1: Subscription upgrade query
    query1 = "I want to upgrade to Pro plan for ACC-1234"
    print(f"🔍 Query: {query1}")
    
    # Tool calls that LLM would make
    account_id = await extract_account_id(query1)
    print(f"📋 Tool: extract_account_id() → {account_id}")
    
    intent = await identify_query_intent(query1)
    print(f"🎯 Tool: identify_query_intent() → {intent}")
    
    account_info = await get_account_info(account_id)
    print(f"👤 Tool: get_account_info() → Plan: {account_info['subscription_plan']}")
    
    if intent["type"] == "subscription_change":
        target_plan = intent["details"].get("target_plan", "cm-pro")
        result = await process_subscription_change(account_id, target_plan)
        print(f"🔄 Tool: process_subscription_change() → {result[:80]}...")
    
    print("\n" + "="*70 + "\n")
    
    # Example 2: Permission check query
    query2 = "Can I add more users to ACC-5678?"
    print(f"🔍 Query: {query2}")
    
    account_id = await extract_account_id(query2)
    print(f"📋 Tool: extract_account_id() → {account_id}")
    
    intent = await identify_query_intent(query2)
    print(f"🎯 Tool: identify_query_intent() → {intent}")
    
    if intent["type"] == "permission_check":
        action = intent["details"].get("action", "add_users")
        permission_result = await check_permission(account_id, action)
        print(f"🔐 Tool: check_permission() → {permission_result}")
        
        if permission_result["has_permission"]:
            user_info = await get_user_management_info(account_id)
            print(f"👥 Tool: get_user_management_info() → {user_info[:80]}...")
    
    print("\n" + "="*70 + "\n")
    
    # Example 3: Plan comparison
    print("🔍 Query: Tell me about all subscription plans")
    plans = await compare_subscription_plans()
    print(f"📊 Tool: compare_subscription_plans() → Available Plans:")
    for plan_key, plan_info in plans['plans'].items():
        print(f"   • {plan_info['name']}: ${plan_info['price']}/month - {plan_info['user_limit']} users")


if __name__ == "__main__":
    asyncio.run(demonstrate_mcp_tools())