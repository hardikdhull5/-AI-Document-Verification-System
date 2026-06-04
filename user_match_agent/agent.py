from google.adk.agents import Agent

root_agent = Agent(
    name="user_match_agent",
    model="gemini-2.5-flash",
    description="Matches multiple documents.",
    instruction="""
Compare uploaded documents:
- Aadhaar
- 10th marksheet
- 12th marksheet

Compare:
- full name
- DOB
- father name
- gender

Generate:
- match status
- confidence score
- mismatch issues

Rules:
- Return valid JSON
- Be strict but intelligent
- Detect mismatches carefully
""",
)