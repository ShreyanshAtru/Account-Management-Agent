"""Example of how an LLM would interact with the Account Management MCP Server."""

import asyncio
from typing import Dict, Any

# Simulated MCP client calls (in real usage, LLM makes these calls)
class MockMCPClient:
    """Mock MCP client to demonstrate tool usage."""
    
    def __init__(self):
        # Import the actual tools from mcp_server
        from mcp_server import (
            get_account_info, check_permission, process_subscription_change,
            get_user_management_info, get_subscription_details, 
            compare_subscription_plans, extract_account_id, identify_query_intent
        )
        
        self.tools = {
            "get_account_info": get_account_info,
            "check_permission": check_permission,
            "process_subscription_change": process_subscription_change,
            "get_user_management_info": get_user_management_info,
            "get_subscription_details": get_subscription_details,
            "compare_subscription_plans": compare_subscription_plans,
            "extract_account_id": extract_account_id,
            "identify_query_intent": identify_query_intent
        }
    
    async def call_tool(self, tool_name: str, **kwargs) -> Any:
        """Simulate MCP tool call."""
        tool = self.tools.get(tool_name)
        if tool:
            return await tool(**kwargs)
        return {"error": f"Tool {tool_name} not found"}


async def demonstrate_mcp_workflow():
    """Demonstrate how LLM would use MCP tools to handle queries."""
    
    client = MockMCPClient()
    
    print("=== Account Management MCP Server Demo ===\n")
    
    # Example 1: User wants to upgrade subscription
    query1 = "I want to upgrade to Pro plan for ACC-1234"
    print(f"Query: {query1}")
    
    # Step 1: Extract account ID
    account_id = await client.call_tool("extract_account_id", query=query1)
    print(f"Extracted Account ID: {account_id}")
    
    # Step 2: Identify intent
    intent = await client.call_tool("identify_query_intent", query=query1)
    print(f"Intent: {intent}")
    
    # Step 3: Get account info
    account_info = await client.call_tool("get_account_info", account_id=account_id)
    print(f"Account Info: {account_info}")
    
    # Step 4: Process subscription change
    if intent["type"] == "subscription_change":
        target_plan = intent["details"].get("target_plan", "cm-pro")
        result = await client.call_tool("process_subscription_change", 
                                      account_id=account_id, target_plan=target_plan)
        print(f"Subscription Change Result: {result[:100]}...")
    
    print("\n" + "="*60 + "\n")
    
    # Example 2: User asks about permissions
    query2 = "Can I add more users to ACC-5678?"
    print(f"Query: {query2}")
    
    # Extract and process
    account_id = await client.call_tool("extract_account_id", query=query2)
    intent = await client.call_tool("identify_query_intent", query=query2)
    
    if intent["type"] == "permission_check":
        action = intent["details"].get("action", "add_users")
        permission_result = await client.call_tool("check_permission", 
                                                 account_id=account_id, action=action)
        print(f"Permission Check: {permission_result}")
    
    print("\n" + "="*60 + "\n")
    
    # Example 3: Compare all plans
    print("Query: Tell me about all subscription plans")
    plans = await client.call_tool("compare_subscription_plans")
    print(f"Available Plans: {list(plans['plans'].keys())}")
    for plan_key, plan_info in plans['plans'].items():
        print(f"  {plan_info['name']}: ${plan_info['price']}/month - {plan_info['user_limit']} users")


if __name__ == "__main__":
    asyncio.run(demonstrate_mcp_workflow())