from providers import ask

ROLE_PROMPTS = {
"analyst": """Analyze the source and task. Separate facts, calculations, assumptions, and recommendations. Cite page/sheet/slide/table locations where possible. List missing evidence and uncertainty.""",
"reviewer": """Independently re-read the source and solve the task. Do NOT assume another answer is correct. Identify errors, unsupported claims, omissions, calculation issues, and source locations with severity.""",
"challenger": """Act as a skeptical red-team reviewer. Try to falsify the analysis. Find contradictions, edge cases, boundary conditions, hidden assumptions, unit/date/version mismatches, and alternative interpretations. Do not invent evidence.""",
"auditor": """Compare the source, analyst output, independent review, and challenge findings. Resolve only what evidence supports. Output status (PASS / PASS WITH ISSUES / FAIL), verified findings, disagreements, unresolved issues, severity, human actions, and audit trail. Never claim certainty without evidence."""
}

def run_review(source_text, task, configs):
    results = {}
    c = configs["analyst"]
    results["analyst"] = ask(c["provider"], c["model"], ROLE_PROMPTS["analyst"],
        f"TASK:\\n{task}\\n\\nSOURCE:\\n{source_text}")
    # Independent reviewer receives the original source, not the Analyst's answer.
    c = configs["reviewer"]
    results["reviewer"] = ask(c["provider"], c["model"], ROLE_PROMPTS["reviewer"],
        f"TASK:\\n{task}\\n\\nSOURCE:\\n{source_text}")
    c = configs["challenger"]
    results["challenger"] = ask(c["provider"], c["model"], ROLE_PROMPTS["challenger"],
        f"TASK:\\n{task}\\n\\nSOURCE:\\n{source_text}\\n\\nANALYST:\\n{results['analyst']}\\n\\nINDEPENDENT REVIEW:\\n{results['reviewer']}")
    c = configs["auditor"]
    results["auditor"] = ask(c["provider"], c["model"], ROLE_PROMPTS["auditor"],
        f"TASK:\\n{task}\\n\\nSOURCE:\\n{source_text}\\n\\nANALYST:\\n{results['analyst']}\\n\\nREVIEWER:\\n{results['reviewer']}\\n\\nCHALLENGER:\\n{results['challenger']}")
    return results
