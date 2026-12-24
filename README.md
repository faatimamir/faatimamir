<div align="center">
  <p><sub><b>PROFILE.PY</b> &nbsp; / &nbsp; 001</sub></p>
  <h1>Fatima Mir</h1>
  <p><strong>AI Engineer</strong> &nbsp;·&nbsp; FireFly Tech Solutions &nbsp;·&nbsp; Islamabad, Pakistan</p>
  <p>Building retrieval systems, LLM products, and reliable AI backends.</p>
</div>

```python
fatima = {
    "role": "AI Engineer",
    "at": "FireFly Tech Solutions",
    "builds": [
        "retrieval and RAG systems",
        "LLM-powered products",
        "agent and tool workflows",
        "Python / TypeScript backends",
        "document processing and upload-validation tools",
    ],
    "currently_interested_in": [
        "search quality",
        "evaluation and observability",
        "reliable tool use",
    ],
    "engineering_question": "Can we inspect why the system gave this answer?",
}
```

<p align="center">
  <a href="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=18&pause=1100&color=55776F&center=true&vCenter=true&width=760&height=45&lines=Building+retrieval-first+AI+systems;RAG+%C2%B7+hybrid+search+%C2%B7+reranking;Making+LLM+answers+traceable;Python+backends+%C2%B7+agentic+workflows">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=18&pause=1100&color=55776F&center=true&vCenter=true&width=760&height=45&lines=Building+retrieval-first+AI+systems;RAG+%C2%B7+hybrid+search+%C2%B7+reranking;Making+LLM+answers+traceable;Python+backends+%C2%B7+agentic+workflows" alt="Rotating description of my AI engineering work" />
  </a>
</p>

<p align="center">
  <a href="https://fatima-portfolio-gamma.vercel.app/"><img src="https://img.shields.io/badge/PORTFOLIO-55776F?style=flat-square&labelColor=202A2E" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/faatimamir/"><img src="https://img.shields.io/badge/LINKEDIN-55776F?style=flat-square&labelColor=202A2E" alt="LinkedIn" /></a>
  <a href="https://github.com/faatimamir"><img src="https://img.shields.io/badge/GITHUB-55776F?style=flat-square&labelColor=202A2E" alt="GitHub" /></a>
  <img src="https://img.shields.io/github/followers/faatimamir?style=flat-square&label=followers&color=55776F&labelColor=202A2E" alt="GitHub followers" />
  <img src="https://custom-icon-badges.demolab.com/github/stars/faatimamir?style=flat-square&label=repo%20stars&color=55776F&labelColor=202A2E&logo=star" alt="GitHub repository stars" />
  <img src="https://komarev.com/ghpvc/?username=faatimamir&style=flat-square&color=55776F&label=profile%20views" alt="Profile views" />
</p>

I work on the part between a prompt and a useful answer: finding the right context, ranking it, deciding what the model should see, and building reliable backends around that workflow. I also build Python tooling for document processing, conversion, and safer file uploads.

> **Focus:** retrieval quality · answer traceability · reliable AI systems

## Engineering note of the day

<!-- ENGINEERING_NOTE:START -->
> “Measure where the system fails, not only how often it succeeds.”
<!-- ENGINEERING_NOTE:END -->

---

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
**Open source** · Python · FastAPI · Elasticsearch · [Repository](https://github.com/faatimamir/elastic-lens) · [PyPI](https://pypi.org/project/elastic-lens/)

A reusable dashboard and Python tool for inspecting Elasticsearch clusters. Explore cluster health, indices, mappings, documents, and index-level diagnostics through a browser-based interface.

### 04 — FileOps
**Open source** · Python · Document processing · [Repository](https://github.com/faatimamir/FileOps) · [PyPI](https://pypi.org/project/fileops/)

A unified Python toolkit for detecting, reading, extracting, validating, transforming, and exporting files. It includes PDF, Word, PowerPoint, spreadsheet, and structured-data workflows, plus upload inspection, file-integrity checks, streaming helpers, and conversion pipelines. Supported parser dependencies are installed with the package.

```bash
pip install fileops
```

Includes runnable Google Colab cookbooks for getting started, spreadsheets, documents, conversion, and upload validation.

### 05 — MCP server & client
**TypeScript** · Model Context Protocol · [Repository](https://github.com/faatimamir/mcp-server-and-client)

Hands-on MCP server and client using the official TypeScript SDK — exploring how tools are exposed and consumed, with Zod schemas and AI SDK / Gemini integration.

---

## Selected repositories

<p align="center">
  <a href="https://github.com/faatimamir/elastic-lens"><img src="./profile/pin-elastic-lens.svg" width="48%" alt="Elastic Lens repository card" /></a>
  <a href="https://github.com/faatimamir/FileOps"><img src="./profile/pin-fileops.svg" width="48%" alt="FileOps repository card" /></a>
</p>
<p align="center">
  <a href="https://github.com/faatimamir/mcp-server-and-client"><img src="./profile/pin-mcp.svg" width="48%" alt="MCP server and client repository card" /></a>
  <a href="https://github.com/faatimamir/ASL_detection"><img src="./profile/pin-sign-language.svg" width="48%" alt="Sign language recognition repository card" /></a>
</p>
<p align="center">
  <a href="https://github.com/faatimamir/RAG-implemenation-upload-pdf-doc-txt-files"><img src="./profile/pin-rag.svg" width="48%" alt="RAG implementation repository card" /></a>
</p>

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

**Documents / data tooling**  
PDF · DOCX · PPTX · XLSX · CSV · JSON · YAML · Parquet · file validation · conversion pipelines

**ML / computer vision**  
PyTorch · TensorFlow · scikit-learn · OpenCV · MediaPipe · Hugging Face

---

## GitHub activity

<p align="center">
  <img src="./profile/stats.svg" width="49%" alt="GitHub statistics" />
  <img src="./profile/streak.svg" width="49%" alt="GitHub contribution streak" />
</p>
<p align="center">
  <img src="./profile/top-langs.svg" width="58%" alt="Most used languages" />
</p>

### Recent activity

<!--START_SECTION:activity-->
- Commented on [#61](https://github.com/Vedantgitbot/booth/issues/61) in [Vedantgitbot/booth](https://github.com/Vedantgitbot/booth)
- Pushed 1 commit to [faatimamir/pydantic](https://github.com/faatimamir/pydantic)
- Pushed 1 commit to [faatimamir/elasticsearch](https://github.com/faatimamir/elasticsearch)
- Commented on [#27](https://github.com/Richicinschi/awesome-agent-workflows/issues/27) in [Richicinschi/awesome-agent-workflows](https://github.com/Richicinschi/awesome-agent-workflows)
- Commented on [#145](https://github.com/aieng-abdullah/production-rag-assistant/issues/145) in [aieng-abdullah/production-rag-assistant](https://github.com/aieng-abdullah/production-rag-assistant)
- Commented on [#316](https://github.com/complydoc/complydoc/issues/316) in [complydoc/complydoc](https://github.com/complydoc/complydoc)
<!--END_SECTION:activity-->

---

## Questions I keep asking

- Did **retrieval** find the right source, or merely something that looks similar?
- Can someone inspect **where an answer came from**?
- What happens when a **tool, model provider, or background task** fails?
- Can I test the important behaviour without depending on a **live model call**?

Those questions tend to shape how I build.

---

**Have an interesting AI, retrieval, document-processing, or backend problem?**  
[See my portfolio](https://fatima-portfolio-gamma.vercel.app/) · [Connect on LinkedIn](https://www.linkedin.com/in/faatimamir/)
