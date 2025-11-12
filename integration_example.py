"""Example showing how to integrate the refactored Account Management Agent with the existing orchestration system."""

import asyncio
import json
import logging
from typing import Any, Dict, List, Optional

# Import the refactored agent
from orchestration_integration import AccountManagementAgent

logger = logging.getLogger(__name__)


class LLMUtils:
    """Mock LLM utilities for demonstration."""
    def __init__(self, base_url: str = "http://localhost:11434", model_name: str = "llama2"):
        self.base_url = base_url
        self.model_name = model_name

    def generate_response(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Generate a mock response."""
        return f"Mock LLM response for query: {prompt[:50]}..."


class AgentOrchestrator:
    """Updated orchestrator with the refactored Account Management Agent."""
    
    def __init__(self, llm_utils: LLMUtils, knowledge_base: Dict[str, Any] = None, vector_db: Dict[str, Any] = None):
        self.llm_utils = llm_utils
        self.knowledge_base = knowledge_base or {}
        self.vector_db = vector_db or {}
        self.conversations = {}

        # Initialize the refactored Account Management Agent
        self.account_agent = AccountManagementAgent(llm_utils)
        
        logger.info("Agent Orchestrator initialized with refactored Account Management Agent")

    async def process_query(self, query: str, conversation_id: Optional[str] = None) -> Dict[str, Any]:
        """Process a customer query through the appropriate agent."""
        
        # For this example, we'll route account-related queries directly to the account agent
        if self._is_account_query(query):
            response = await self.account_agent.process(query)
            agent_type = "account"
        else:
            # Handle other query types with a generic response
            response = "This query would be handled by other specialized agents (Product, Technical, Billing, etc.)"
            agent_type = "general"

        # Update conversation history
        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = []
        
        self.conversations[conversation_id].append({
            "query": query,
            "response": response,
            "agent": agent_type
        })

        return {
            "response": response,
            "agent": agent_type,
            "conversation_id": conversation_id or "new_conversation"
        }

    def _is_account_query(self, query: str) -> bool:
        """Simple heuristic to identify account-related queries."""
        account_keywords = [
            "account", "subscription", "plan", "upgrade", "downgrade", 
            "user", "permission", "tier", "ACC-", "add user", "billing"
        ]
        return any(keyword.lower() in query.lower() for keyword in account_keywords)


async def main():
    """Demonstration of the integrated system."""
    print("=== Account Management Agent Integration Demo ===\n")
    
    # Initialize the orchestrator with the refactored agent
    llm_utils = LLMUtils()
    orchestrator = AgentOrchestrator(llm_utils)
    
    # Test queries
    test_queries = [
        "I want to upgrade my subscription to Pro for account ACC-1234",
        "Can I add more users to my account ACC-5678?",
        "What features are included in my current plan ACC-1234?",
        "Tell me about your Enterprise plan features",
        "I need help with a technical issue"  # Non-account query
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"--- Test {i} ---")
        print(f"Query: {query}")
        
        result = await orchestrator.process_query(query, f"conversation_{i}")
        
        print(f"Agent: {result['agent']}")
        print(f"Response: {result['response'][:200]}...")
        print("-" * 60)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())