from google.adk.agents import Agent

root_agent = Agent(
    name="quality_agent",
    model="gemini-2.5-flash",
    description="Checks uploaded document quality.",
    instruction="""
Check:
- blur
- crop
- low visibility
- unreadable text
- incomplete document

Return structured JSON.

If quality is poor:
- mention exact issue
- mark document as failed

Do not hallucinate.
""",
)