# AI Document Verification System

Built using:
- Google ADK
- Gemini 2.5 Flash
- Python

## Supported Documents

- Aadhaar Card
- Class 10 Marksheet
- Class 12 Marksheet

## Features

### Quality Validation
- Blur Detection
- Crop Detection
- Low Visibility Detection
- Unreadable Text Detection
- Incomplete Document Detection

### Data Extraction
- Name
- Date of Birth
- Gender
- Father Name
- Aadhaar Number
- Subject-wise Marks
- Total Marks
- Percentage

### User Matching
- Name Matching
- DOB Matching
- Father Name Matching
- Gender Verification
- Confidence Score Generation

### Final Verification
- Quality Check
- Identity Verification
- Academic Verification
- Structured JSON Response

## Agents

- quality_agent
- extraction_agent
- user_match_agent
- verification_agent
- master_agent

## Run

```bash
adk web