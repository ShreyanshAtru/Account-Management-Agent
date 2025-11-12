"""Refactored Account Management Agent with modular design."""

import asyncio
import json
import logging
from typing import Any, Dict, List, Optional

from account_service import AccountService
from permission_manager import PermissionManager
from query_parser import QueryParser
from response_builder import ResponseBuilder
from subscription_config import SubscriptionConfig
from subscription_manager import SubscriptionManager

logger = logging.getLogger(__name__)


class AccountManagementAgent:
    """Account Management Agent for TechSolutions customer support."""
    
    SYSTEM_PROMPT = """
    You are an Account Management Agent for TechSolutions customer support.
    You specialize in helping customers with:
    - Subscription plans and tier information
    - Subscription upgrades and downgrades
    - Account permissions and access control
    - User management and licensing
    
    When responding to customer queries:
    1. Be precise about subscription details, pricing, and features
    2. Clearly explain the benefits and limitations of different tiers
    3. Guide customers through subscription changes step-by-step
    4. Verify permissions before suggesting actions
    5. Maintain a professional, helpful, and empathetic tone
    
    Keep responses clear, actionable, and focused on the customer's specific needs.
    """
    
    def __init__(self, llm_utils):
        self.llm_utils = llm_utils
        self.account_service = AccountService()
        self.permission_manager = PermissionManager()
        self.query_parser = QueryParser()
        self.response_builder = ResponseBuilder()
        self.subscription_manager = SubscriptionManager()
        
        logger.info("Account Management Agent initialized")
    

    

    

    

    

    

    

    
    async def process(self, query: str, conversation_history: List[Dict[str, Any]] = None) -> str:
        """Process an account management query."""
        logger.info(f"Processing account query: {query}")
        
        account_id = self.query_parser.extract_account_id(query)
        
        if not account_id:
            if self._is_generic_query(query):
                return await self._handle_generic_query(query)
            return "I'd be happy to help with that, but I'll need your account ID first. Could you please provide it?"
        
        account_data = await self.account_service.get_account(account_id)
        
        if "error" in account_data:
            return self._handle_account_error(account_data, account_id)
        
        intent = self.query_parser.identify_intent(query)
        logger.info(f"Query intent identified: {intent}")
        
        return await self._route_query(intent, query, account_data)
    
    def _is_generic_query(self, query: str) -> bool:
        """Check if query is generic (not account-specific)."""
        generic_keywords = ["what is", "tell me about", "explain", "difference between"]
        return any(keyword in query.lower() for keyword in generic_keywords)
    
    def _handle_account_error(self, account_data: Dict[str, Any], account_id: str) -> str:
        """Handle account retrieval errors."""
        if account_data.get("error") == "account_not_found":
            return (
                f"I couldn't find an account with ID {account_id}. "
                f"Please verify the account ID and try again. "
                f"If you need assistance locating your account ID, please let me know!"
            )
        return (
            "I'm experiencing technical difficulties accessing account information. "
            "Please try again in a moment, or contact our technical support team if the issue persists."
        )
    
    async def _route_query(self, intent: Dict[str, Any], query: str, account_data: Dict[str, Any]) -> str:
        """Route query to appropriate handler based on intent."""
        handlers = {
            "subscription_change": self._handle_subscription_change,
            "permission_check": self._handle_permission_check,
            "user_management": self._handle_user_management,
            "subscription_info": self._handle_subscription_info
        }
        
        handler = handlers.get(intent["type"], self._handle_general_account_query)
        return await handler(query, account_data, intent)
    
    async def _handle_generic_query(self, query: str) -> str:
        """Handle generic queries about subscriptions."""
        prompt = f"""
        Customer query: {query}
        
        Available subscription tiers:
        {json.dumps(SubscriptionConfig.TIERS, indent=2, default=str)}
        
        Please provide a helpful comparison or explanation of TechSolutions subscription plans.
        """
        
        return self.llm_utils.generate_response(prompt, self.SYSTEM_PROMPT)
    
    async def _handle_subscription_change(self, query: str, account_data: Dict[str, Any], intent: Dict[str, Any]) -> str:
        """Handle subscription change requests."""
        current_plan = self.account_service.get_current_plan(account_data)
        target_plan = intent["details"].get("target_plan")
        
        if not target_plan:
            available_plans = ", ".join(SubscriptionConfig.get_all_tier_names())
            return (
                f"I'd be happy to help you change your subscription! "
                f"You're currently on the {current_plan.upper()} plan. "
                f"Which plan would you like to switch to? "
                f"We offer {available_plans} plans."
            )
        
        return self.subscription_manager.process_subscription_change(
            account_data.get("account_id"),
            current_plan,
            target_plan,
            account_data
        )
    
    async def _handle_permission_check(self, query: str, account_data: Dict[str, Any], intent: Dict[str, Any]) -> str:
        """Handle permission verification queries."""
        action = intent["details"].get("action", "unknown")
        permission_result = self.permission_manager.check_permission(account_data, action)
        return self.response_builder.build_permission_response(permission_result, action)
    
    async def _handle_user_management(self, query: str, account_data: Dict[str, Any], intent: Dict[str, Any]) -> str:
        """Handle user management queries."""
        return self.response_builder.build_user_management_response(account_data)
    
    async def _handle_subscription_info(self, query: str, account_data: Dict[str, Any], intent: Dict[str, Any]) -> str:
        """Handle subscription information queries."""
        return self.response_builder.build_subscription_info_response(account_data)
    
    async def _handle_general_account_query(self, query: str, account_data: Dict[str, Any], intent: Dict[str, Any]) -> str:
        """Handle general account queries using LLM."""
        subscription = account_data.get("subscription", {})
        users = account_data.get("users", [])
        
        account_summary = {
            "account_id": account_data.get("account_id"),
            "plan": subscription.get("plan"),
            "status": subscription.get("status"),
            "user_count": len(users),
            "users": users
        }
        
        prompt = f"""
        Customer query: {query}
        
        Account information:
        {json.dumps(account_summary, indent=2)}
        
        Subscription tier details:
        {json.dumps(SubscriptionConfig.TIERS, indent=2, default=str)}
        
        Please provide a helpful, specific response to this account management query.
        """
        
        return self.llm_utils.generate_response(prompt, self.SYSTEM_PROMPT)


# --- Mock and Execution Block for Demonstration ---

class MockLLMUtils:
    """A mock LLM utils class for demonstration purposes."""
    def generate_response(self, prompt: str, system_prompt: str) -> str:
        logger.info("MockLLMUtils generating response.")
        return f"This is a mock LLM response based on the following prompt:\n---\n{prompt}"

if __name__ == '__main__':
    import asyncio

    # Configure logging to see agent's internal messages
    logging.basicConfig(level=logging.INFO)

    # --- Main execution ---
    async def main():
        print("--- Running Account Management Agent Demonstration ---")
        
        # 1. Initialize the agent with the mock LLM utils
        mock_llm = MockLLMUtils()
        agent = AccountManagementAgent(llm_utils=mock_llm)
        
        # 2. Define a sample query to test the agent
        # You can change this query to test different scenarios
        sample_query = "I want to change my subscription plan for my id ACC-1234? and also I want to check my permissions."
        
        print(f"\n[USER QUERY]: {sample_query}\n")
        
        # 3. Process the query and get the response
        response = await agent.process(sample_query)
        
        # 4. Print the agent's response
        print("[AGENT RESPONSE]:")
        print(response)
        print("\n--- End of Demonstration ---")

    # Run the async main function
    asyncio.run(main())