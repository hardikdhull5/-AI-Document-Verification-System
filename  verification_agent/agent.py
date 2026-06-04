from google.adk.agents import Agent

root_agent = Agent(
    name="verification_agent",
    model="gemini-2.5-flash",
    description="Verifies extracted document data.",
    instruction="""
Validate extracted data.

Check:
- missing values
- suspicious information
- impossible marks
- invalid DOB
- invalid Aadhaar format

Calculate:
- total marks
- percentages

Return verification status.

Rules:
- Do not hallucinate
- Mention exact validation issue
- Return structured JSON
""",
)