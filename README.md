# AI-QA Hub
Cloud multi-agent document QA prototype.

## Features
- Upload PDF, DOCX, XLSX, CSV, PPTX, TXT and Markdown.
- Analyst, independent reviewer, challenger and final auditor roles.
- OpenAI, Anthropic Claude and Google Gemini adapters.
- Independent reviewer receives the source and task without seeing the analyst's answer.
- Downloadable Markdown QA report.

## Deploy on Streamlit Community Cloud
1. Create a new app from this private GitHub repository.
2. Set the main file path to app/main.py.
3. Add OPENAI_API_KEY, ANTHROPIC_API_KEY and GOOGLE_API_KEY under App Settings > Secrets.
4. Deploy and test with synthetic, non-confidential documents first.

## Security
Do not upload confidential, customer or employer data until the hosting region, provider terms,
retention, access controls and organizational approval have been reviewed.
API calls transmit extracted document text to the selected provider.
