# Account Management MCP Server Integration

## 🚀 **MCP Server Overview**

The Account Management system has been converted to an **MCP (Model Context Protocol) server** that exposes specialized tools for LLMs to handle account-related queries.

## 🛠️ **Available MCP Tools**

### **1. Account Information**
```python
@mcp.tool()
async def get_account_info(account_id: str) -> Dict[str, Any]:
    """Get account information including subscription details and users."""
```

### **2. Permission Checking**
```python
@mcp.tool()
async def check_permission(account_id: str, action: str) -> Dict[str, Any]:
    """Check if account has permission for a specific action."""
```

### **3. Subscription Management**
```python
@mcp.tool()
async def process_subscription_change(account_id: str, target_plan: str) -> str:
    """Process subscription upgrade or downgrade request."""
```

### **4. User Management**
```python
@mcp.tool()
async def get_user_management_info(account_id: str) -> str:
    """Get user management information including available slots."""
```

### **5. Subscription Details**
```python
@mcp.tool()
async def get_subscription_details(account_id: str) -> str:
    """Get detailed subscription information including features and pricing."""
```

### **6. Plan Comparison**
```python
@mcp.tool()
async def compare_subscription_plans() -> Dict[str, Any]:
    """Get comparison of all available subscription plans."""
```

### **7. Query Processing**
```python
@mcp.tool()
async def extract_account_id(query: str) -> Optional[str]:
    """Extract account ID from natural language query."""

@mcp.tool()
async def identify_query_intent(query: str) -> Dict[str, Any]:
    """Identify the intent of a customer query."""
```

## 🔄 **LLM Workflow with MCP Tools**

### **Example 1: Subscription Upgrade**
```
User Query: "I want to upgrade to Pro plan for ACC-1234"

LLM Tool Calls:
1. extract_account_id(query) → "ACC-1234"
2. identify_query_intent(query) → {"type": "subscription_change", "target_plan": "cm-pro"}
3. get_account_info(account_id="ACC-1234") → Current plan info
4. process_subscription_change(account_id="ACC-1234", target_plan="cm-pro") → Upgrade response

LLM Response: "You're already on the CM-Pro plan. If you'd like to explore other options..."
```

### **Example 2: Permission Check**
```
User Query: "Can I add more users to ACC-5678?"

LLM Tool Calls:
1. extract_account_id(query) → "ACC-5678"
2. identify_query_intent(query) → {"type": "permission_check", "action": "add_users"}
3. check_permission(account_id="ACC-5678", action="add_users") → Permission result

LLM Response: "Yes, you can add users! You have 4 user slot(s) available..."
```

## 🚀 **Running the MCP Server**

### **Start the Server**
```bash
python mcp_server.py
```

### **Test with Client Example**
```bash
python mcp_client_example.py
```

## 🔧 **Integration Benefits**

### **1. Tool-Based Architecture**
- Each business function is a separate MCP tool
- LLMs can compose tools to handle complex queries
- Clear separation between LLM reasoning and business logic

### **2. Structured Responses**
- Tools return structured data that LLMs can process
- Consistent error handling across all tools
- Type-safe interfaces with clear documentation

### **3. Scalability**
- Tools can be called independently or in combination
- Easy to add new tools without changing existing ones
- LLMs can discover and use tools dynamically

### **4. Maintainability**
- Business logic remains in specialized modules
- MCP layer is thin and focused on tool exposure
- Changes to business rules don't affect MCP interface

## 📊 **Tool Usage Patterns**

### **Simple Queries** (Single Tool Call)
- Account info: `get_account_info()`
- Plan comparison: `compare_subscription_plans()`
- Permission check: `check_permission()`

### **Complex Queries** (Multiple Tool Calls)
- Subscription changes: `extract_account_id()` → `get_account_info()` → `process_subscription_change()`
- User management: `extract_account_id()` → `check_permission()` → `get_user_management_info()`

### **Query Processing** (Helper Tools)
- Intent identification: `identify_query_intent()`
- Account extraction: `extract_account_id()`

## 🎯 **LLM Integration Example**

```python
# LLM receives user query
user_query = "I want to upgrade to Enterprise for ACC-1234"

# LLM makes tool calls
account_id = await extract_account_id(user_query)
intent = await identify_query_intent(user_query)
account_info = await get_account_info(account_id)

if intent["type"] == "subscription_change":
    result = await process_subscription_change(
        account_id=account_id, 
        target_plan=intent["details"]["target_plan"]
    )
    
# LLM formats final response using tool results
```

## 🔍 **Error Handling**

All tools include consistent error handling:
- Account not found errors
- Invalid parameter validation
- Structured error responses for LLM processing

## 📈 **Advantages Over Direct Agent**

1. **Composability**: LLMs can combine tools creatively
2. **Transparency**: Clear tool calls show reasoning process
3. **Flexibility**: Tools can be used in different combinations
4. **Debugging**: Easy to trace which tools were called
5. **Extensibility**: New tools can be added without changing existing workflow

The MCP server transforms the Account Management Agent into a **tool-based system** that LLMs can use more effectively and transparently.