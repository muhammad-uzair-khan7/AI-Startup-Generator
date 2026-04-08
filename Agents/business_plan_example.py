"""
Example usage of the Business Plan Generator module.

This demonstrates how to use both Agent 1 (Business Information Agent)
and Agent 2 (Market Information Agent) to generate a complete business plan.
"""

from business_plan_generator import (
    generate_business_plan,
    create_business_info_agent,
    create_market_info_agent,
    check_business_name_trademark,
    BusinessInformation,
    MarketInformation
)


def example_1_full_business_plan():
    """
    Example 1: Generate a complete business plan using the main orchestration function.
    This runs both agents in sequence and returns a comprehensive business plan.
    """
    print("=" * 80)
    print("EXAMPLE 1: Full Business Plan Generation")
    print("=" * 80)
    
    result = generate_business_plan()
    
    if result["status"] == "success":
        plan = result["business_plan"]
        print("\n✓ Business plan generated successfully!\n")
        print("Business Information:")
        print("-" * 40)
        print(plan["business_information"][:500] + "..." if len(plan["business_information"]) > 500 else plan["business_information"])
        print("\n" + "Market Information:")
        print("-" * 40)
        print(plan["market_information"][:500] + "..." if len(plan["market_information"]) > 500 else plan["market_information"])
    else:
        print(f"✗ Failed to generate business plan: {result['error']}")


def example_2_trademark_validation():
    """
    Example 2: Validate multiple business name options for trademark availability.
    Shows how Agent 1 would use the trademark checking tool.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 2: Trademark Validation for Multiple Names")
    print("=" * 80)
    
    business_names = [
        "InnovateTech Solutions",
        "Google",
        "CloudSync Pro",
        "Apple Inc",
        "QuantumLeap AI"
    ]
    
    print("\nChecking business name availability:\n")
    for name in business_names:
        status = check_business_name_trademark(name)
        print(f"  • {name}")
        print(f"    {status}\n")


def example_3_individual_agents():
    """
    Example 3: Use agents independently for specific tasks.
    Useful when you only need business planning or market analysis separately.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 3: Using Agents Independently")
    print("=" * 80)
    
    # Create business info agent
    print("\n1. Running Business Information Agent...")
    business_agent = create_business_info_agent()
    business_result = business_agent.invoke({
        "input": "Create a business plan for an AI-powered content management system"
    })
    print("   ✓ Business plan generated")
    
    # Create market info agent
    print("\n2. Running Market Information Agent...")
    market_agent = create_market_info_agent()
    market_result = market_agent.invoke({
        "input": "Analyze the market for AI-powered content management systems"
    })
    print("   ✓ Market analysis completed")
    
    print("\nAgent execution completed successfully!")


def example_4_custom_business_planning():
    """
    Example 4: Use the business agent with custom input for specific scenarios.
    Demonstrates how to tailor business plan generation for specific needs.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 4: Custom Business Planning Scenario")
    print("=" * 80)
    
    custom_scenario = """
    Create a business plan for a B2B SaaS platform with these specifications:
    - Product: Automated workflow orchestration for enterprise AI agents
    - Target: Fortune 500 companies in financial services and healthcare
    - Market: Enterprise AI automation (estimated $50B+ TAM)
    - Competitive advantage: 10x faster deployment than competitors
    - Timeline: Beta in 6 months, GA in 12 months
    """
    
    print("\nCustom Scenario:")
    print(custom_scenario)
    
    print("\nGenerating specialized business plan...")
    
    business_agent = create_business_info_agent()
    result = business_agent.invoke({"input": custom_scenario})
    
    print("\n✓ Custom business plan generated")
    print(f"Output preview: {str(result['output'])[:300]}...")


def example_5_business_information_structure():
    """
    Example 5: Understanding the BusinessInformation data structure.
    Shows what fields are included in the structured business plan output.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 5: Business Information Structure")
    print("=" * 80)
    
    print("\nBusinessInformation model fields:")
    print("-" * 40)
    
    # Display the field information
    fields = [
        ("business_name", "The official name of the business"),
        ("business_details", "Detailed description of business concept, vision, and value proposition"),
        ("budget", "Approximate budget for starting the business in USD"),
        ("audience", "Detailed description of the targeted audience in the niche"),
        ("revenue_model", "How the business will generate revenue"),
        ("startup_timeline", "Timeline for business launch and key milestones"),
        ("competitive_advantage", "Key competitive advantages and differentiators")
    ]
    
    for field_name, description in fields:
        print(f"\n  {field_name}:")
        print(f"    {description}")


if __name__ == "__main__":
    """
    Run examples to demonstrate the Business Plan Generator capabilities.
    Uncomment the examples you want to run.
    """
    
    # Basic examples (requires GOOGLE_API_KEY configured)
    # example_2_trademark_validation()      # No API calls needed
    # example_5_business_information_structure()  # No API calls needed
    
    # Advanced examples (requires GOOGLE_API_KEY)
    # example_1_full_business_plan()
    # example_3_individual_agents()
    # example_4_custom_business_planning()
    
    print("✓ Example module loaded successfully!")
    print("\nTo run examples, uncomment them in the if __name__ == '__main__' block")
    print("\nAvailable examples:")
    print("  1. example_1_full_business_plan() - Full plan generation with both agents")
    print("  2. example_2_trademark_validation() - Validate multiple business names")
    print("  3. example_3_individual_agents() - Run agents independently")
    print("  4. example_4_custom_business_planning() - Custom scenario planning")
    print("  5. example_5_business_information_structure() - Understand data structure")
