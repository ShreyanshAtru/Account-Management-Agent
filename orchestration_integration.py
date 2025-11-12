"""Integration layer for the refactored Account Management Agent with the existing orchestration system."""

import asyncio
import json
import logging
from typing import Any, Dict, List, Optional

from agent_implementations import AccountManagementAgent as RefactoredAccountAgent

logger = logging.getLogger(__name__)


class BaseAgent:
    """Base Agent class for compatibility with existing orchestration."""
    def __init__(self, llm_utils):
        self.llm_utils = llm_utils

    def process(self, query: str, conversation_history: List[Dict[str, Any]] = None) -> str:
        """Process a query and return a response"""
        raise NotImplementedError("Subclasses must implement this method")


class AccountManagementAgent(BaseAgent):
    """Account Management Agent integrated with existing orchestration system."""
    
    def __init__(self, llm_utils):
        super().__init__(llm_utils)
        self.refactored_agent = RefactoredAccountAgent(llm_utils)
        logger.info("Account Management Agent initialized for orchestration")
    
    async def process(self, query: str, conversation_history: List[Dict[str, Any]] = None) -> str:
        """Process an account management query using the refactored implementation."""
        return await self.refactored_agent.process(query, conversation_history)


# For backward compatibility with synchronous orchestration systems
class SyncAccountManagementAgent(BaseAgent):
    """Synchronous wrapper for the Account Management Agent."""
    
    def __init__(self, llm_utils):
        super().__init__(llm_utils)
        self.async_agent = AccountManagementAgent(llm_utils)
        logger.info("Synchronous Account Management Agent initialized")
    
    def process(self, query: str, conversation_history: List[Dict[str, Any]] = None) -> str:
        """Process query synchronously by running async method."""
        try:
            # Try to get existing event loop
            loop = asyncio.get_event_loop()
            if loop.is_running():
                # If loop is running, create a new task
                import concurrent.futures
                with concurrent.futures.ThreadPoolExecutor() as executor:
                    future = executor.submit(asyncio.run, self.async_agent.process(query, conversation_history))
                    return future.result()
            else:
                # If no loop is running, use asyncio.run
                return asyncio.run(self.async_agent.process(query, conversation_history))
        except RuntimeError:
            # Fallback: create new event loop
            return asyncio.run(self.async_agent.process(query, conversation_history))


if __name__ == "__main__":
    # Test the integration
    class MockLLMUtils:
        def generate_response(self, prompt: str, system_prompt: str) -> str:
            return f"Mock response for: {prompt[:50]}..."
    
    async def test_integration():
        print("Testing Account Management Agent Integration")
        
        mock_llm = MockLLMUtils()
        agent = AccountManagementAgent(mock_llm)
        
        test_queries = [
            "I want to upgrade to Pro plan for ACC-1234",
            "Can I add users to ACC-5678?",
            "What's my current subscription for ACC-1234?"
        ]
        
        for query in test_queries:
            print(f"\nQuery: {query}")
            response = await agent.process(query)
            print(f"Response: {response[:100]}...")
    
    asyncio.run(test_integration())