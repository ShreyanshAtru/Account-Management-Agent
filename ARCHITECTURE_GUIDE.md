# Account Management Agent - Architecture Guide

## 🏗️ **System Flow Overview**

```
User Query → Query Parser → Intent Router → Specialized Handler → Response Builder → User
     ↓              ↓             ↓              ↓                ↓
Account ID    Intent Type    Route Logic    Business Logic    Formatted Response
```

## 🚀 **Starting Point & Entry Flow**

### 1. **Entry Point**: `agent_implementations.py`
```python
# User starts here
agent = AccountManagementAgent(llm_utils)
response = await agent.process("I want to upgrade to Pro for ACC-1234")
```

### 2. **Processing Pipeline**:
```
process() → extract_account_id() → get_account() → identify_intent() → route_query() → handler → response
```

## 📋 **Step-by-Step Architecture Flow**

### **Step 1: Query Parsing** (`query_parser.py`)
```python
# Input: "I want to upgrade to Pro for ACC-1234"
# Extracts: account_id = "ACC-1234"
# Identifies: intent = {"type": "subscription_change", "target_plan": "cm-pro"}
```

### **Step 2: Account Retrieval** (`account_service.py`)
```python
# Fetches account data for ACC-1234
# Returns: {"account_id": "ACC-1234", "subscription": {"plan": "CM-Pro"}, "users": [...]}
```

### **Step 3: Intent Routing** (`agent_implementations.py`)
```python
# Routes to appropriate handler based on intent type:
handlers = {
    "subscription_change": _handle_subscription_change,
    "permission_check": _handle_permission_check,
    "user_management": _handle_user_management,
    "subscription_info": _handle_subscription_info
}
```

### **Step 4: Business Logic Processing**
- **Subscription Changes** → `subscription_manager.py`
- **Permission Checks** → `permission_manager.py`
- **Response Formatting** → `response_builder.py`

### **Step 5: Response Generation**
```python
# Returns formatted response to user
"You're already on the CM-Pro plan. If you'd like to explore other options..."
```

## 🔧 **Core Components Breakdown**

### **Configuration Layer** (`subscription_config.py`)
```python
TIERS = {
    "cm-basic": SubscriptionTier(name="CM-Basic", user_limit=5, price=49.00),
    "cm-pro": SubscriptionTier(name="CM-Pro", user_limit=20, price=149.00),
    "cm-enterprise": SubscriptionTier(name="CM-Enterprise", user_limit=∞, price="Custom")
}
```

### **Data Layer** (`account_service.py`)
```python
# Mock accounts for testing
MOCK_ACCOUNTS = {
    "ACC-1234": {"subscription": {"plan": "CM-Pro"}, "users": [...]},
    "ACC-5678": {"subscription": {"plan": "CM-Basic"}, "users": [...]}
}
```

### **Business Logic Layer**
- **Permission Rules** (`permission_manager.py`): Tier-based access control
- **Subscription Logic** (`subscription_manager.py`): Upgrade/downgrade processing
- **Query Understanding** (`query_parser.py`): Intent extraction

### **Presentation Layer** (`response_builder.py`)
```python
# Formats responses for different query types
build_permission_response()
build_user_management_response()
build_subscription_info_response()
```

## 🎯 **Example Execution Trace**

**Query**: `"Can I add users to ACC-5678?"`

1. **Parse**: Extract `ACC-5678`, identify `permission_check` intent
2. **Fetch**: Get account data (CM-Basic plan, 1 user)
3. **Check**: Permission for `add_users` → ✅ (4 slots available)
4. **Build**: Format response with instructions
5. **Return**: "Yes, you can add users! You have 4 user slot(s) available..."

## 🔄 **Integration Points**

### **With Existing Orchestration**:
```python
# orchestration_integration.py provides compatibility
class AccountManagementAgent(BaseAgent):
    def __init__(self, llm_utils):
        self.refactored_agent = RefactoredAccountAgent(llm_utils)
    
    async def process(self, query, history=None):
        return await self.refactored_agent.process(query, history)
```

## 📊 **Module Dependencies**

```
agent_implementations.py (Main Orchestrator)
├── account_service.py (Data Access)
├── query_parser.py (Input Processing)
├── permission_manager.py (Business Rules)
│   └── subscription_config.py (Configuration)
├── subscription_manager.py (Subscription Logic)
│   └── subscription_config.py
└── response_builder.py (Output Formatting)
    └── subscription_config.py
```

## 🎮 **Quick Start**

```bash
# Test the system
python3 demo.py

# See integration example
python3 integration_example.py
```

## 🔍 **Detailed Component Functions**

### **Query Parser** (`query_parser.py`)
- Extracts account IDs using regex patterns
- Identifies query intent (subscription_change, permission_check, etc.)
- Parses target subscription plans from natural language

### **Account Service** (`account_service.py`)
- Retrieves account data (mock implementation)
- Provides helper methods for user counts and plan information
- Handles account not found scenarios

### **Permission Manager** (`permission_manager.py`)
- Defines tier-based permission rules
- Checks user limits, API access, feature availability
- Provides human-readable permission explanations

### **Subscription Manager** (`subscription_manager.py`)
- Processes subscription change requests
- Validates plan transitions (upgrade/downgrade)
- Checks user compatibility for downgrades
- Builds detailed change responses with feature comparisons

### **Response Builder** (`response_builder.py`)
- Formats responses for different query types
- Provides step-by-step instructions
- Includes upgrade suggestions and feature explanations

## 🎯 **Supported Query Types**

1. **Subscription Changes**: "I want to upgrade to Pro for ACC-1234"
2. **Permission Checks**: "Can I add users to my account?"
3. **User Management**: "How many users can I add?"
4. **Subscription Info**: "What features are in my current plan?"
5. **Generic Queries**: "Tell me about Enterprise plan"

## 🔧 **Extension Points**

### Adding New Subscription Tier:
```python
# In subscription_config.py
"cm-premium": SubscriptionTier(
    name="CM-Premium",
    user_limit=50,
    price=299.00,
    features=[...]
)
```

### Adding New Permission:
```python
# In permission_manager.py
"advanced_reporting": {
    "cm-basic": False,
    "cm-pro": False,
    "cm-premium": True,
    "cm-enterprise": True
}
```

The architecture follows **clean separation of concerns** where each module has one job, making it easy to understand, test, and extend.