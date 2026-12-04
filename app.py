
def analyze_business_idea(idea):
    idea = idea.strip()

    if not idea:
        return "Please enter a business idea first."

    words = idea.split()

    result = f"""
====================================
        VENTUREMIND AI
    BUSINESS IDEA ANALYZER
====================================

Your Business Idea:
{idea}

IDEA OVERVIEW
Your idea has been received for preliminary
business analysis.

INITIAL INSIGHTS
- Idea length: {len(words)} words
- Character count: {len(idea)}
- Main focus: Business concept exploration

RECOMMENDED NEXT STEPS
1. Identify your target customers.
2. Understand the problem you will solve.
3. Research existing competitors.
4. Estimate possible costs.
5. Develop a basic business plan.

====================================
       END OF ANALYSIS
====================================
"""
    return result


print("Welcome to VentureMind AI!")
print("Your Business & Startup Assistant")
print("------------------------------------")

business_idea = input("Enter your business idea: ")

analysis = analyze_business_idea(business_idea)

print(analysis)
