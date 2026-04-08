# Business Plan Generator Module

## Overview

The `business_plan_generator.py` module provides a comprehensive system for generating complete business plans using two specialized AI agents. It takes business ideas from the idea generator, validates business names against trademark databases, and performs detailed market analysis to create a structured, actionable business plan.

## Architecture

### Two-Agent System

#### **Agent 1: Business Information Agent**
Generates comprehensive business plans from selected ideas with creative naming and strategic planning.

**Responsibilities:**
- Retrieves and analyzes business ideas from idea_generator
- Develops detailed business concepts and value propositions
- Creates creative, memorable business names
- Validates business name availability via trademark checking
- Generates alternative names if primary choice is taken
- Produces structured BusinessInformation output with all required fields

**Tools Available:**
1. `fetch_idea_from_generator()` - Imports idea generator results for context
2. `check_business_name_trademark(business_name)` - Validates trademark availability
3. `fetch_market_analysis(business_niche)` - Retrieves market context

#### **Agent 2: Market Information Agent**
Analyzes market dynamics and presents competitive intelligence for business planning.

**Responsibilities:**
- Analyzes competitive landscape and market dynamics
- Identifies market trends and growth opportunities
- Assesses market saturation levels
- Evaluates barriers to entry
- Identifies high-value keywords and target segments
- Produces structured MarketInformation output

**Tools Available:**
1. `fetch_market_analysis(business_niche)` - Retrieves market analysis data

## Data Structures

### BusinessInformation (Pydantic Model)
Structured output for complete business planning:

```python
class BusinessInformation(BaseModel):
    business_name: str              # Verified available business name
    business_details: str           # Vision, concept, value proposition
    budget: int                     # Startup budget in USD
    audience: str                   # Target audience description
    revenue_model: str              # Revenue generation strategy
    startup_timeline: str           # Launch timeline and milestones
    competitive_advantage: str      # Key differentiators
```

### MarketInformation (Pydantic Model)
Structured output for market analysis:

```python
class MarketInformation(BaseModel):
    competitors: list[str]          # Main competitors and analysis
    market_size: str                # Market size and growth
    market_trends: list[str]        # Current trends and opportunities
    keywords: list[str]             # High-value keywords for niche
    market_saturation: str          # Saturation level assessment
    target_segments: list[str]      # Specific market segments
    barriers_to_entry: str          # Entry barriers and challenges
```

### BusinessPlanOutput (Pydantic Model)
Complete business plan combining both analyses:

```python
class BusinessPlanOutput(BaseModel):
    business_info: BusinessInformation
    market_info: MarketInformation
    overall_assessment: str         # Viability and recommendations
```

## Tools Reference

### Tool 1: fetch_idea_from_generator()
**Purpose:** Import and retrieve business ideas from the idea_generator module

**Usage:**
```python
from business_plan_generator import fetch_idea_from_generator

ideas = fetch_idea_from_generator()
# Returns formatted business ideas for planning
```

**Returns:**
- Formatted string containing top business ideas from idea generator
- Provides context for business planning in Agent 1

### Tool 2: check_business_name_trademark(business_name: str)
**Purpose:** Validate if a proposed business name is available or trademarked

**Features:**
- Checks against common reserved names database
- Returns availability status
- Suggests alternatives if name is taken
- Extensible to integrate with USPTO or other trademark APIs

**Usage:**
```python
from business_plan_generator import check_business_name_trademark

result = check_business_name_trademark("InnovateTech Solutions")
# ✓ AVAILABLE: 'InnovateTech Solutions' appears to be available...
```

**Returns:**
- ✓ AVAILABLE: Name is available for registration
- ⚠️ TRADEMARK ALERT: Name is taken, with alternative suggestions

### Tool 3: fetch_market_analysis(business_niche: str)
**Purpose:** Retrieve and integrate market analysis data for business niche

**Usage:**
```python
from business_plan_generator import fetch_market_analysis

analysis = fetch_market_analysis("AI-powered Customer Service")
```

**Returns:**
- Market analysis context ready for Agent 2 processing

## Main Functions

### create_business_info_agent()
Creates and configures Agent 1 for business plan generation.

**Returns:** `AgentExecutor` - Ready-to-use agent for business planning

**Example:**
```python
from business_plan_generator import create_business_info_agent

agent = create_business_info_agent()
result = agent.invoke({
    "input": "Generate a comprehensive business plan with validated business name"
})
```

### create_market_info_agent()
Creates and configures Agent 2 for market analysis.

**Returns:** `AgentExecutor` - Ready-to-use agent for market analysis

**Example:**
```python
from business_plan_generator import create_market_info_agent

agent = create_market_info_agent()
result = agent.invoke({
    "input": "Analyze market for AI customer service solutions"
})
```

### generate_business_plan(idea_context: str = None)
**Main orchestration function** - Coordinates both agents to generate complete business plans.

**Parameters:**
- `idea_context` (optional): Additional context about the business idea

**Returns:** Dictionary with complete business plan

**Example:**
```python
from business_plan_generator import generate_business_plan

plan = generate_business_plan()

if plan["status"] == "success":
    business_info = plan["business_plan"]["business_information"]
    market_info = plan["business_plan"]["market_information"]
    print(f"Generated: {business_info}")
else:
    print(f"Error: {plan['error']}")
```

## Integration with Other Modules

### Connection to idea_generator.py
- The business plan generator imports `ideasgenerator` from idea_generator
- Uses research agent outputs to identify pain points
- Builds business concepts from generated ideas

### Connection to market_analysis_agent.py
- Integrates market analysis data for competitive intelligence
- Extends MarketInformation with analysis from market_analysis_agent
- Provides structured market insights for business viability assessment

## Configuration

### LLM Models
The module uses Google's Gemini models with specific temperature settings:

```python
# Business planning - creative but grounded (temp: 0.8)
business_model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.8)

# Market analysis - analytical and precise (temp: 0.1)
market_model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.1)

# General analysis - balanced approach (temp: 0.5)
analysis_model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.5)
```

### Environment Variables
Required in `.env` file:
```
GOOGLE_API_KEY=your_google_api_key
# Optional for future trademark API integration:
trademark_api_key=your_trademark_api_key
```

## Usage Examples

### Example 1: Full Business Plan Generation
```python
from business_plan_generator import generate_business_plan

# Generate complete business plan
result = generate_business_plan()

if result["status"] == "success":
    plan = result["business_plan"]
    print("Business Information:")
    print(plan["business_information"])
    print("\nMarket Information:")
    print(plan["market_information"])
else:
    print(f"Generation failed: {result['error']}")
```

### Example 2: Validate Business Name Only
```python
from business_plan_generator import check_business_name_trademark

names_to_check = ["TechVision", "Google", "InnovateLabs"]

for name in names_to_check:
    status = check_business_name_trademark(name)
    print(f"{name}: {status}")
```

### Example 3: Custom Agent Configuration
```python
from business_plan_generator import create_business_info_agent

agent = create_business_info_agent()

custom_input = """
Based on AI agent frameworks, create a business plan for:
- SaaS platform for AI workflow automation
- Target: Enterprise customers
"""

result = agent.invoke({"input": custom_input})
print(result["output"])
```

### Example 4: Direct Agent Usage
```python
from business_plan_generator import (
    create_business_info_agent,
    create_market_info_agent
)

# Independent agent usage
business_agent = create_business_info_agent()
business_plan = business_agent.invoke({
    "input": "Generate business plan for drone delivery startup"
})

market_agent = create_market_info_agent()
market_analysis = market_agent.invoke({
    "input": "Analyze drone delivery market"
})
```

## Error Handling

The module includes comprehensive error handling:

1. **Idea Generator Errors:** Gracefully handles failures and provides fallback context
2. **Trademark API Errors:** Uses default availability status with error logging
3. **LLM Errors:** Returns error messages with diagnostic information
4. **Agent Execution Errors:** Wrapped in try-except with user-friendly error messages

## Output Format

### Success Response
```json
{
    "status": "success",
    "business_plan": {
        "business_information": "Detailed business plan...",
        "market_information": "Market analysis...",
        "generated_at": "2026-04-08T15:23:57Z"
    }
}
```

### Error Response
```json
{
    "status": "error",
    "error": "Error message details",
    "message": "Business plan generation failed. Check your API keys and network connection."
}
```

## Extensibility

### Adding New Tools
Tools can be added to either agent by:

1. Creating a new `@tool` decorated function
2. Adding it to the `tools` list in the agent creation function
3. Including tool description and parameters in docstring

### Integrating Real APIs
The trademark check and market analysis tools are designed for easy API integration:

```python
@tool(parse_docstring=True)
def check_business_name_trademark(business_name: str) -> str:
    # Replace simulation with actual API call
    url = f"https://api.trademark-service.com/check?name={business_name}"
    response = requests.get(url, headers={"Authorization": f"Bearer {api_key}"})
    return process_response(response)
```

## Performance Considerations

- **Agent Iterations:** Limited to 10 for business agent, 8 for market agent to prevent excessive API calls
- **Model Selection:** Uses efficient gemini-1.5-flash for balance between speed and quality
- **Temperature Settings:** Optimized for creative yet realistic outputs

## Dependencies

- `pydantic` - Data validation and structured models
- `langchain` - Agent framework and tools
- `langchain_google_genai` - Google Gemini integration
- `requests` - HTTP requests for API calls
- `python-dotenv` - Environment variable management

## Future Enhancements

1. **Real Trademark API Integration:** Connect to USPTO or similar services
2. **Database Persistence:** Store generated business plans in database
3. **Plan Templates:** Industry-specific business plan templates
4. **Financial Modeling:** Include revenue projections and financial forecasts
5. **SWOT Analysis:** Automated strengths, weaknesses, opportunities, threats analysis
6. **Funding Strategy:** Investment strategy and capital requirements planning
7. **Risk Assessment:** Comprehensive risk analysis and mitigation strategies

## Troubleshooting

### Issue: Agent not producing output
**Solution:** Ensure GOOGLE_API_KEY is set in .env file

### Issue: Trademark check always returns available
**Solution:** This is expected in current implementation. Production version will integrate real API.

### Issue: Market analysis incomplete
**Solution:** Ensure market_analysis_agent.py is properly configured and connected

## Contact & Support

For issues or questions, refer to project documentation or contact the development team.
