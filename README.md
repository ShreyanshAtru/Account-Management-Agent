# Refactored Account Management Agent

This project has been refactored from a monolithic design into a modular, maintainable architecture.

## Architecture Overview

The code is now organized into focused, single-responsibility modules:

### Core Modules

- **`subscription_config.py`** - Centralized subscription tier definitions and configuration
- **`account_service.py`** - Account data retrieval and management operations  
- **`permission_manager.py`** - Permission checking logic based on subscription tiers
- **`query_parser.py`** - Query parsing and intent identification
- **`subscription_manager.py`** - Subscription change processing and validation
- **`response_builder.py`** - Response formatting for different query types
- **`agent_implementations.py`** - Main agent orchestration and coordination

## Key Improvements

### 1. **Separation of Concerns**
- Each module has a single, well-defined responsibility
- Business logic is separated from data access and presentation
- Easy to test individual components in isolation

### 2. **Maintainability**
- Configuration changes only require updates to `subscription_config.py`
- New subscription tiers can be added without touching other modules
- Permission rules are centralized and easily modified

### 3. **Reusability**
- Components can be reused across different agents or applications
- Clear interfaces make integration straightforward
- Modular design supports different deployment scenarios

### 4. **Testability**
- Each module can be unit tested independently
- Mock implementations are easy to create and inject
- Clear dependencies make testing scenarios predictable

### 5. **Readability**
- Code is organized by functionality rather than mixed together
- Smaller files are easier to understand and navigate
- Clear naming conventions and documentation

## Usage

```python
from agent_implementations import AccountManagementAgent

# Initialize with your LLM utilities
agent = AccountManagementAgent(llm_utils=your_llm_utils)

# Process customer queries
response = await agent.process("I want to upgrade to Pro plan for ACC-1234")
```

## Running the Demo

```bash
python demo.py
```

This will run several test scenarios to demonstrate the agent's capabilities.

## Module Dependencies

```
agent_implementations.py
├── account_service.py
├── permission_manager.py
│   └── subscription_config.py
├── query_parser.py
├── subscription_manager.py
│   └── subscription_config.py
└── response_builder.py
    └── subscription_config.py
```

## Adding New Features

1. **New Subscription Tier**: Update `SubscriptionConfig.TIERS` in `subscription_config.py`
2. **New Permission**: Add to `PermissionManager.PERMISSION_RULES` in `permission_manager.py`  
3. **New Query Intent**: Extend `QueryParser.identify_intent()` in `query_parser.py`
4. **New Response Type**: Add method to `ResponseBuilder` in `response_builder.py`

The modular design makes extending functionality straightforward while maintaining code quality.