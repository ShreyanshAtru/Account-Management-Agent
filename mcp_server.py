"""Account Management MCP Server using FastMCP."""

import asyncio
from typing import Dict, Any, Optional

# Conditional import for FastMCP
try:
    from fastmcp import FastMCP
    HAS_FASTMCP = True
except ImportError:
    print("FastMCP not installed. Install with: pip install fastmcp")
    HAS_FASTMCP = False
    
    # Mock FastMCP for demonstration
    class FastMCP:
        def __init__(self, name):
            self.name = name
            self.tools = {}
        
        def tool(self):
            def decorator(func):
                self.tools[func.__name__] = func
                return func
            return decorator
        
        def run(self):
            print(f"Mock MCP Server '{self.name}' with tools: {list(self.tools.keys())}")

from account_service import AccountService
from permission_manager import PermissionManager
from query_parser import QueryParser
from response_builder import ResponseBuilder
from subscription_config import SubscriptionConfig
from subscription_manager import SubscriptionManager

# Initialize MCP server
mcp = FastMCP("Account Management Server")

# Initialize components
account_service = AccountService()
permission_manager = PermissionManager()
query_parser = QueryParser()
response_builder = ResponseBuilder()
subscription_manager = SubscriptionManager()


@mcp.tool()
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


@mcp.tool()
async def check_permission(account_id: str, action: str) -> Dict[str, Any]:
    """Check if account has permission for a specific action (add_users, api_access, custom_reports, etc.)."""
    account_data = await account_service.get_account(account_id)
    if "error" in account_data:
        return {"error": f"Account {account_id} not found"}
    
    permission_result = permission_manager.check_permission(account_data, action)
    return {
        "has_permission": permission_result["has_permission"],
        "reason": permission_result["reason"],
        "current_plan": permission_result["current_plan"]
    }


@mcp.tool()
async def process_subscription_change(account_id: str, target_plan: str) -> str:
    """Process subscription upgrade or downgrade request."""
    account_data = await account_service.get_account(account_id)
    if "error" in account_data:
        return f"Account {account_id} not found"
    
    current_plan = account_service.get_current_plan(account_data)
    return subscription_manager.process_subscription_change(
        account_id, current_plan, target_plan, account_data
    )


@mcp.tool()
async def get_user_management_info(account_id: str) -> str:
    """Get user management information including available slots and instructions."""
    account_data = await account_service.get_account(account_id)
    if "error" in account_data:
        return f"Account {account_id} not found"
    
    return response_builder.build_user_management_response(account_data)


@mcp.tool()
async def get_subscription_details(account_id: str) -> str:
    """Get detailed subscription information including features and pricing."""
    account_data = await account_service.get_account(account_id)
    if "error" in account_data:
        return f"Account {account_id} not found"
    
    return response_builder.build_subscription_info_response(account_data)


@mcp.tool()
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


@mcp.tool()
async def extract_account_id(query: str) -> Optional[str]:
    """Extract account ID from natural language query."""
    return query_parser.extract_account_id(query)


@mcp.tool()
async def identify_query_intent(query: str) -> Dict[str, Any]:
    """Identify the intent of a customer query."""
    return query_parser.identify_intent(query)


if __name__ == "__main__":
    mcp.run()