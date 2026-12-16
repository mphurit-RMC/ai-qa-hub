import os

def _secret(name):
    value = os.getenv(name, "")
    if value:
        return value
    try:
        import streamlit as st
        return str(st.secrets.get(name, ""))
    except Exception:
        return ""

def ask(provider: str, model: str, system: str, prompt: str) -> str:
    provider = provider.lower()
    if provider == "openai":
        from openai import OpenAI
        key = _secret("OPENAI_API_KEY")
        if not key: raise RuntimeError("OPENAI_API_KEY is not configured")
        client = OpenAI(api_key=key)
        r = client.chat.completions.create(model=model, temperature=0.1,
            messages=[{"role":"system","content":system},{"role":"user","content":prompt}])
        return r.choices[0].message.content or ""
    if provider == "anthropic":
        import anthropic
        key = _secret("ANTHROPIC_API_KEY")
        if not key: raise RuntimeError("ANTHROPIC_API_KEY is not configured")
        client = anthropic.Anthropic(api_key=key)
        r = client.messages.create(model=model, max_tokens=5000, temperature=0.1,
            system=system, messages=[{"role":"user","content":prompt}])
        return "\n".join(b.text for b in r.content if getattr(b, "type", "") == "text")
    if provider == "google":
        import google.generativeai as genai
        key = _secret("GOOGLE_API_KEY")
        if not key: raise RuntimeError("GOOGLE_API_KEY is not configured")
        genai.configure(api_key=key)
        m = genai.GenerativeModel(model, system_instruction=system)
        return m.generate_content(prompt, generation_config={"temperature":0.1}).text
    raise ValueError(f"Unknown provider: {provider}")