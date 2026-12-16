import streamlit as st
from dotenv import load_dotenv

# Streamlit runs this file from the app directory, so use sibling-module imports.
from extract import extract_file
from workflow import run_review

load_dotenv()
st.set_page_config(page_title="AI-QA Hub", page_icon="🧪", layout="wide")
st.title("AI-QA Hub")
st.caption("Multi-agent document review • Private cloud prototype")
st.warning("Prototype: extracted document text is sent to selected AI provider APIs. Do not upload confidential/customer data until your organization approves provider, region, retention, and access controls.")

with st.sidebar:
    st.header("Agent configuration")
    providers = ["openai", "anthropic", "google"]
    defaults = {"analyst":("openai","gpt-4.1"),"reviewer":("anthropic","claude-sonnet-4-20250514"),"challenger":("google","gemini-2.5-pro"),"auditor":("openai","gpt-4.1")}
    configs = {}
    for role, (dp, dm) in defaults.items():
        st.subheader(role.title())
        p = st.selectbox(f"{role.title()} provider", providers, index=providers.index(dp), key=f"{role}_p")
        model_default = dm if p == dp else {"openai":"gpt-4.1","anthropic":"claude-sonnet-4-20250514","google":"gemini-2.5-pro"}[p]
        m = st.text_input(f"{role.title()} model ID", value=model_default, key=f"{role}_m")
        configs[role] = {"provider":p,"model":m}

uploaded = st.file_uploader("Upload a file", type=["pdf","docx","xlsx","xlsm","csv","pptx","txt","md"])
task = st.text_area("What should the agents check?", placeholder="Check internal consistency, verify figures and formulas, identify missing controls, and produce a prioritized issue log.", height=120)

if uploaded and task.strip() and st.button("Run multi-agent QA", type="primary"):
    try:
        with st.spinner("Extracting source content..."):
            source = extract_file(uploaded.name, uploaded.getvalue())
        st.info(f"Extracted {len(source):,} characters. Original file is not modified.")
        with st.spinner("Running Analyst → Independent Reviewer → Challenger → Final Auditor..."):
            results = run_review(source, task, configs)
        st.success("Workflow completed. Human verification is still required for material decisions.")
        for role, output in results.items():
            with st.expander(role.title(), expanded=(role == "auditor")):
                st.markdown(output)
        report = "\\n\\n".join(f"# {role.title()}\\n\\n{output}" for role, output in results.items())
        st.download_button("Download QA report (.md)", report, file_name="ai_qa_report.md", mime="text/markdown")
    except Exception as e:
        st.error(f"Workflow stopped: {e}")
elif uploaded or task:
    st.caption("Upload a supported file and enter a review task to begin.")
