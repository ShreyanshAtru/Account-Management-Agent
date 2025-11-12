"""Demo script for the refactored Account Management Agent."""

import asyncio
import logging
from agent_implementations import AccountManagementAgent, MockLLMUtils

# Configure logging
logging.basicConfig(level=logging.INFO)

async def main():
    """Run demonstration of the refactored agent."""
    print("--- Running Refactored Account Management Agent Demo ---")
    
    # Initialize agent
    mock_llm = MockLLMUtils()
    agent = AccountManagementAgent(llm_utils=mock_llm)
    
    # Test queries
    test_queries = [
        "I want to upgrade to Pro plan for account ACC-1234",
        "Can I add more users to my account ACC-5678?",
        "What features are included in my current plan for ACC-1234?",
        "Tell me about the difference between Basic and Pro plans"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n--- Test {i} ---")
        print(f"Query: {query}")
        print("Response:")
        
        try:
            response = await agent.process(query)
            print(response)
        except Exception as e:
            print(f"Error: {e}")
        
        print("-" * 50)

if __name__ == "__main__":
    asyncio.run(main())