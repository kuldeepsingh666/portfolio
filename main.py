import streamlit as st

st.set_page_config(page_title="Kuldeep Singh | AI Engineer", page_icon="🤖")

# Title
st.title("KULDEEP SINGH - Data Scientist (AI Engineer)")

st.write("""
📍 **Location:** Pune  
📞 **Phone:** +91 7387236721  | ✉ **Email:** [kuldeepsinghofficial@zohomail.in](mailto:kuldeepsinghofficial@zohomail.in)  
**LinkedIn:** [linkedin.com/in/kuldeepsingh666](https://www.linkedin.com/in/kuldeepsingh666/)  | **GitHub:** [github.com/kuldeepsingh666](https://github.com/kuldeepsingh666)
""")

# Technical Skills
st.header("TECHNICAL SKILLS")
st.write("""
- **Languages:** Python, Go, SQL
- **AI Agents & LLMs:** Agentic AI, Multi-Agent Systems, LangChain, LangGraph, Google ADK, Gemini SDK, RAG, Tool Calling, Function Calling, Evals
- **Backend & APIs:** FastAPI, Flask, REST APIs, Webhooks, Celery, Scrapy
- **Databases & Vector DBs:** PostgreSQL, Qdrant, SQLite, Redis (caching)
- **Cloud & DevOps:** AWS (Bedrock, EC2, S3, Lambda), Google Cloud (Cloud Run), Docker, GitHub Actions, Linux, Bash
- **Observability:** Langfuse, Tracing, Experiment Tracking, Prompt Evaluation
""")

# Experience
st.header("PROFESSIONAL EXPERIENCE")

st.subheader("Data Scientist (AI Engineer) | Aventior")
st.markdown("*April 2026 – Present*")
st.markdown(r"""
- Architected a multi-agent statistical analytics copilot, powered by AWS Bedrock, that autonomously creates and updates chart/widget visualizations and answers complex statistical queries directly against PostgreSQL data spanning 100+ tables and thousands of rows of drug manufacturing parameters, eliminating traditional dashboard navigation. Instrumented Langfuse compliance-grade audit trails for full traceability of AI-generated calculations.
- Led migration from a single-pass VLM OCR pipeline (67% accuracy, 15–20 false positives) to an agentic two-pass OCR system for handwritten GMP forms: a second pass over tables and boxes flags cells where the passes disagree and verifies extracted markdown against page images, raising accuracy to 92% and cutting false positives to 1.
- Building an AI agent that parses 500+ page drug manufacturing PDFs (fixed-template forms with handwritten entries) to automatically flag documentation issues such as missing signatures and tick marks.
- Pioneered the company's evaluation-driven migration of GenAI agents and VLM workloads from self-managed EC2 to Amazon Bedrock: on VLM OCR/extraction, ~50–60% lower cost (\$40–60 vs \$100–120/month at 20–30K pages) and 5–10× higher concurrency (50+ vs 5–10 pages) with no latency degradation. Also migrating the vector DB from Weaviate to Qdrant.
""")

st.subheader("AI/ML Engineer | Wissen Research")
st.markdown("*January 2024 – April 2026*")
st.markdown("""
- Built a multi-agent infringement-search system, used internally by IP analysts and offered to external users on free trial, that takes over first-pass research by surfacing candidate infringing products and baseline evidence. Cut end-to-end case turnaround from ~1 week to 3–4 days, freeing analysts for evidence linking and deeper search.
- Shipped a full-stack Claim Chart Generation Tool (React + FastAPI) that cut report drafting from 4+ hours to 20–40 minutes (~85–90%) and reduced junior hiring needs. It became the most widely used internal product.
- Architected a RAG pipeline (Qwen3 embeddings + Qdrant + reranking, on Google Cloud Run) replacing manual boolean searches across thousands of 3GPP, IEEE, and ITU standards documents: analysts paste a patent claim and get ranked, citation-grounded passages.
- Built an automated ingestion pipeline: Scrapy scrapers detect and download newly published standards PDFs, and scheduled Celery tasks chunk and embed them into Qdrant, keeping the index current with no manual re-indexing.
- Designed stateless FastAPI microservices for horizontal scaling and concurrent agent execution, and instrumented the infringement multi-agent system with Langfuse for end-to-end observability.
""")

# Projects
st.header("PROJECTS")

st.subheader("Patent Invalidation Multi-Agent System")
st.markdown("*May 2025* · Python, Multi-Agent Systems, RAG, Vector Databases, FastAPI")
st.markdown("""
- Designed a multi-agent system in which sub-agents autonomously retrieve prior-art evidence from multiple web sources.
- Built an on-the-fly RAG pipeline to index and retrieve evidence, grounding agent reasoning and reducing hallucinations.
""")

st.subheader("JIRA VirusTotal Security Scanner")
st.markdown("*April 2024* · Python, FastAPI, Webhooks, Security APIs")
st.markdown("""
- Webhook service that scans JIRA attachments via VirusTotal and auto-deletes malicious files with zero manual intervention, using event-driven processing, structured logging, and secure API integrations.
""")

# Education
st.header("EDUCATION")
st.write("""
**Modern College of Arts, Science and Commerce (Autonomous), Pune**  
*2021 – 2024*  
- **Bachelor of Computer Applications (Science)**
- **CGPA:** 8.8
""")

# Footer
st.write("---")
st.write("© 2026 Kuldeep Singh. All Rights Reserved.")
