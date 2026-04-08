# Business Plan Generator - Quick Reference

## 🚀 Quick Start (30 seconds)

```python
from business_plan_generator import generate_business_plan

# Generate complete business plan (both agents)
plan = generate_business_plan()
print(plan)
```

## 📊 Key Classes

### BusinessInformation
```python
class BusinessInformation:
    business_name: str              # "InnovateTech Pro"
    business_details: str           # "AI workflow automation SaaS..."
    budget: int                     # 250000
    audience: str                   # "Enterprise tech companies..."
    revenue_model: str              # "SaaS subscription + services"
    startup_timeline: str           # "6 months to launch..."
    competitive_advantage: str      # "10x faster deployment..."
```

### MarketInformation
```python
class MarketInformation:
    competitors: list[str]          # ["Zapier", "Make", "...]
    market_size: str                # "$50B+ TAM by 2027"
    market_trends: list[str]        # ["AI automation growing..."]
    keywords: list[str]             # ["workflow automation", "AI"]
    market_saturation: str          # "Growing market, room for innovation"
    target_segments: list[str]      # ["Fortune 500 companies", "SMBs"]
    barriers_to_entry: str          # "High integration complexity..."
```

## 🔧 Main Functions

| Function | Purpose | Returns |
|----------|---------|---------|
| `generate_business_plan()` | Full plan (Agent 1 + Agent 2) | Dict with business & market info |
| `create_business_info_agent()` | Create Agent 1 | AgentExecutor |
| `create_market_info_agent()` | Create Agent 2 | AgentExecutor |

## 🛠️ Tools

| Tool | Purpose | Input | Output |
|------|---------|-------|--------|
| `fetch_idea_from_generator()` | Get ideas from idea_generator | None | Ideas context |
| `check_business_name_trademark(name)` | Validate business name | Business name (str) | ✓ AVAILABLE or ⚠️ ALERT |
| `fetch_market_analysis(niche)` | Get market context | Business niche (str) | Market data |

## 📝 Usage Examples

### Example 1: Full Business Plan
```python
result = generate_business_plan()
if result["status"] == "success":
    plan = result["business_plan"]
    business_info = plan["business_information"]
    market_info = plan["market_information"]
```

### Example 2: Check Business Name
```python
from business_plan_generator import check_business_name_trademark

status = check_business_name_trademark("YourCompanyName")
# ✓ AVAILABLE: Name appears to be available...
# ⚠️ TRADEMARK ALERT: Name is taken...
```

### Example 3: Use Agent 1 Independently
```python
from business_plan_generator import create_business_info_agent

agent = create_business_info_agent()
result = agent.invoke({
    "input": "Generate plan for AI chatbot startup"
})
```

### Example 4: Use Agent 2 Independently
```python
from business_plan_generator import create_market_info_agent

agent = create_market_info_agent()
result = agent.invoke({
    "input": "Analyze market for AI chatbot solutions"
})
```

## 🎯 Agent Specs

### Agent 1: Business Information Agent
- **Model:** Gemini 1.5 Flash
- **Temperature:** 0.8 (Creative)
- **Max Iterations:** 10
- **Tools:** 3 (fetch_idea, trademark_check, market_analysis)
- **Output:** BusinessInformation structured data

### Agent 2: Market Information Agent
- **Model:** Gemini 1.5 Flash
- **Temperature:** 0.1 (Analytical)
- **Max Iterations:** 8
- **Tools:** 1 (fetch_market_analysis)
- **Output:** MarketInformation structured data

## 📦 Response Format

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
    "error": "Error details",
    "message": "Business plan generation failed..."
}
```

## 🔗 Integration Points

### Import All
```python
from business_plan_generator import (
    generate_business_plan,
    create_business_info_agent,
    create_market_info_agent,
    check_business_name_trademark,
    fetch_idea_from_generator,
    fetch_market_analysis,
    BusinessInformation,
    MarketInformation,
    BusinessPlanOutput
)
```

### Connect to idea_generator.py
```python
# Automatically imported in fetch_idea_from_generator()
from idea_generator import ideasgenerator
```

### Connect to market_analysis_agent.py
```python
# Ready to integrate in fetch_market_analysis()
# No changes needed when market_analysis_agent.py is ready
```

## ⚙️ Configuration

### Environment Setup
```bash
# .env file required
GOOGLE_API_KEY=your_api_key_here
```

### Python Setup
```bash
# No additional setup required
# Uses existing dependencies from requirements.txt
```

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| Import error | Ensure .env with GOOGLE_API_KEY |
| Agent not responding | Check API key validity |
| Trademark always available | Expected - production uses real API |
| Market data incomplete | Will populate when market_analysis_agent connects |

## 📚 Documentation Files

- **BUSINESS_PLAN_GENERATOR_README.md** - Full API documentation
- **IMPLEMENTATION_SUMMARY.md** - Implementation details
- **business_plan_example.py** - 5 working examples
- **COMPLETION_CHECKLIST.md** - Feature checklist
- **QUICK_REFERENCE.md** - This file

## 🎓 Learning Path

1. Start with `QUICK_REFERENCE.md` (this file) - 5 mins
2. Run `business_plan_example.py` - 10 mins
3. Read `BUSINESS_PLAN_GENERATOR_README.md` - 20 mins
4. Review `business_plan_generator.py` code - 30 mins
5. Integrate into your application - 60 mins

## 📊 Output Samples

### Sample Business Name Check
```
Input: "Google"
Output: ⚠️ TRADEMARK ALERT: 'Google' appears to be already trademarked.
        Suggestions: Google Pro, Google Labs, Google Studio

Input: "CloudWave AI"
Output: ✓ AVAILABLE: 'CloudWave AI' appears to be available for 
        trademark registration. Recommend proceeding with registration.
```

### Sample Business Plan Structure
```
Business Name: InnovateTech Solutions
Business Details: AI-powered workflow automation platform for enterprises
Budget: $500,000
Audience: Enterprise tech companies 500+ employees
Revenue Model: SaaS subscription + professional services
Timeline: Beta in 6 months, GA in 12 months
Competitive Advantage: 10x faster deployment than competitors
```

### Sample Market Analysis
```
Competitors: Zapier, Make.com, Workato, Boomi
Market Size: $50B+ TAM by 2027
Trends: Rapid AI adoption, API-first architecture, low-code movement
Keywords: [workflow automation, AI agents, enterprise integration]
Saturation: Growing market with room for innovation
Segments: Fortune 500, mid-market, startup enterprises
Barriers: High integration complexity, vendor lock-in risk
```

## 🔄 Workflow Diagram

```
User Input
    ↓
generate_business_plan()
    ↓
    ├→ Agent 1: Business Information Agent
    │  ├→ fetch_idea_from_generator()
    │  ├→ check_business_name_trademark()
    │  └→ Output: BusinessInformation
    │
    └→ Agent 2: Market Information Agent
       ├→ fetch_market_analysis()
       └→ Output: MarketInformation
    ↓
BusinessPlanOutput (Combined)
    ↓
Return to User
```

## ✅ Verification Checklist

Before using in production:
- [ ] GOOGLE_API_KEY set in .env
- [ ] All dependencies installed (pip install -r requirements.txt)
- [ ] Tested generate_business_plan() function
- [ ] Tested agent independence
- [ ] Reviewed generated plans for accuracy

---

**For detailed documentation, see:**
- Full API Docs: `BUSINESS_PLAN_GENERATOR_README.md`
- Working Examples: `business_plan_example.py`
- Implementation Details: `IMPLEMENTATION_SUMMARY.md`
