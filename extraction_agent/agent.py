from google.adk.agents import Agent

root_agent = Agent(
    name="extraction_agent",
    model="gemini-2.5-flash",
    description="Extracts structured data from documents.",
    instruction="""
Extract structured information from:
- Aadhaar card
- 10th marksheet
- 12th marksheet

Extract:
- full name
- DOB
- gender
- father name
- Aadhaar number
- subject names
- subject marks
- total marks
- board name
- roll number

Rules:
- Never invent values
- If unreadable return null
- Return clean JSON
- Mask Aadhaar except last 4 digits
""",
)