<p align="center">
  <img src="https://raw.githubusercontent.com/faatimamir/faatimamir/master/assets/profile-banner.svg" alt="Fatima Mir — AI Engineer" width="100%" />
</p>

<p align="center">
  <a href="https://fatima-portfolio-gamma.vercel.app/"><img src="https://img.shields.io/badge/PORTFOLIO-55776F?style=flat-square&labelColor=202A2E" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/faatimamir/"><img src="https://img.shields.io/badge/LINKEDIN-55776F?style=flat-square&labelColor=202A2E" alt="LinkedIn" /></a>
  <a href="https://github.com/faatimamir"><img src="https://img.shields.io/badge/GITHUB-55776F?style=flat-square&labelColor=202A2E" alt="GitHub" /></a>
</p>

I work on the part between a prompt and a useful answer: finding the right context, ranking it, deciding what the model should see, and building reliable backends around that workflow.

> **Focus:** retrieval quality · answer traceability · reliable AI systems

---

<details>
<summary><b>A little introduction, in code</b></summary>

```python
fatima = {
    "role": "AI Engineer",
    "at": "FireFly Tech Solutions",
    "builds": [
        "retrieval and RAG systems",
        "LLM-powered products",
        "agent and tool workflows",
        "Python / TypeScript backends",
    ],
    "currently_interested_in": [
        "search quality",
        "evaluation and observability",
        "reliable tool use",
    ],
    "engineering_question": "Can we inspect why the system gave this answer?",
}
```

</details>

## Selected work

I prefer showing the engineering problem over listing technologies. A few systems that represent my work:

### 01 — AI Attorney
**Production product** · Legal research & drafting · [aiattorney.com.pk](https://www.aiattorney.com.pk/)

AI and backend engineering for a legal platform focused on Pakistani law. The core problem: making legal answers **traceable to the material** used to produce them.

Workflow includes intent-based routing, hybrid (lexical + semantic) retrieval, reranking, context construction, and grounded generation with source references.

[Technical case study](AI-ATTORNEY-CASE-STUDY.md) · [Open the product](https://www.aiattorney.com.pk/)

<sub>Production code and private legal corpus are not published here.</sub>

### 02 — SiteScan Pro
**Live product** · Website auditing · [sitescanpro.org](https://www.sitescanpro.org/)

Product work around crawling sites, examining pages, and presenting audit findings. Included here as shipped product work rather than an open-source codebase.

### 03 — Elastic Lens
**Open source** · FastAPI + Elasticsearch · [Repository](https://github.com/faatimamir/elasticsearch_visualizer)

A FastAPI-backed browser tool for exploring Elasticsearch: discover indices and mappings, search and paginate documents, and manage JSON records through a typed API. System indices are hidden by default.

### 04 — MCP server & client
**TypeScript** · Model Context Protocol · [Repository](https://github.com/faatimamir/mcp-server-and-client)

Hands-on MCP server and client using the official TypeScript SDK — exploring how tools are exposed and consumed, with Zod schemas and AI SDK / Gemini integration.

---

## Open source (outside my own repositories)

| Project | Change | Status |
|:--|:--|:--:|
| [Complydoc #323](https://github.com/complydoc/complydoc/pull/323) | Offline agent-tool guard example and docs | 🟢 Merged |
| [Awesome Agent Workflows #26](https://github.com/Richicinschi/awesome-agent-workflows/pull/26) | Gemini CLI adapter documentation | 🟢 Merged |
| [Awesome Agent Workflows #30](https://github.com/Richicinschi/awesome-agent-workflows/pull/30) | GitHub Copilot CLI adapter documentation | 🟡 Open |
| [BOOTH #86](https://github.com/Vedantgitbot/booth/pull/86) | Evidence comparator: support, contradiction, and neutral scores | 🟡 Open |
| [Elasticsearch #171214](https://github.com/elastic/elasticsearch/pull/171214) | Safer test-helper mutation behavior | 🟡 Open |

---

## Tools I reach for

**AI / orchestration**  
Python · OpenAI API · Gemini · LangChain · LangGraph · tool calling

**Search / retrieval**  
Elasticsearch · BM25 · FAISS · Pinecone · Chroma · hybrid retrieval · reranking

**Backend / infrastructure**  
FastAPI · Flask · Node.js · TypeScript · PostgreSQL · MySQL · Redis · Celery · Docker

**ML / computer vision**  
PyTorch · TensorFlow · scikit-learn · OpenCV · MediaPipe · Hugging Face

---

## Questions I keep asking

- Did **retrieval** find the right source, or merely something that looks similar?
- Can someone inspect **where an answer came from**?
- What happens when a **tool, model provider, or background task** fails?
- Can I test the important behaviour without depending on a **live model call**?

Those questions tend to shape how I build.

---

**Have an interesting AI, retrieval, or backend problem?**  
[See my portfolio](https://fatima-portfolio-gamma.vercel.app/) · [Connect on LinkedIn](https://www.linkedin.com/in/faatimamir/)
