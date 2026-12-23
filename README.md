# Fatima Mir

**AI Engineer · Islamabad, Pakistan**

I spend a lot of time on the part between a prompt and a useful answer: finding the right context, ranking it, deciding what the model should see, and building the backend around that workflow.

> **My focus:** retrieval quality · answer traceability · reliable AI backends

[Portfolio](https://fatima-portfolio-gamma.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/faatimamir/) · [GitHub](https://github.com/faatimamir)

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

## 🧩 **Things I've worked on**

I prefer showing the engineering problem behind a project over listing a wall of technologies. These are a few systems and experiments that represent my work.

### **01 — AI Attorney**
**Production product** · **Legal research and drafting** · [aiattorney.com.pk](https://www.aiattorney.com.pk/)

I work on the AI and backend engineering for a legal platform focused on Pakistani law. A central problem is making **legal answers traceable to the material** used to produce them.

The workflow includes **intent-based routing**, lexical and semantic retrieval, **hybrid candidate selection**, **reranking**, context construction, and answer generation with **source references**. The product supports legal research and document drafting.

[Read the technical case study](https://github.com/faatimamir/faatimamir/blob/master/AI-ATTORNEY-CASE-STUDY.md) · [Open the product](https://www.aiattorney.com.pk/)

<sub>The production code and private legal corpus aren't published in this profile repository.</sub>

### **02 — SiteScan Pro**
**Live product** · **Website auditing** · [sitescanpro.org](https://www.sitescanpro.org/)

A website analysis product focused on **crawling sites**, examining pages, and presenting **audit findings**. I include it here as product work rather than presenting its private codebase as an open-source repository.

[Visit SiteScan Pro](https://www.sitescanpro.org/)

### **03 — Elastic Lens**
**Open-source project** · **Flask + Elasticsearch** · [Repository](https://github.com/faatimamir/elasticsearch_visualizer)

A small interface for exploring an Elasticsearch instance without living in the terminal. It **discovers indices and mapped fields**, searches across fields, paginates through documents, and supports **JSON document edits and deletion**. System indices are hidden from the UI by default.

This is one of my favourite kinds of utility project: a focused tool that makes an infrastructure task easier to inspect.

### **04 — MCP server and client**
**TypeScript** · **Model Context Protocol** · [Repository](https://github.com/faatimamir/mcp-server-and-client)

A hands-on implementation of an **MCP server and client** using the **MCP TypeScript SDK**. It explores how tools are exposed by a server and consumed through a client, with Zod schemas and an AI SDK / Gemini integration in the project dependencies.

[Browse the code](https://github.com/faatimamir/mcp-server-and-client)

### **05 — Talk to Files**
**RAG prototype** · **Streamlit** · [Repository](https://github.com/faatimamir/RAG-implemenation-upload-pdf-doc-txt-files) · [Live demo](https://talk-to-files.streamlit.app/)

An early document-question-answering app. Upload a **PDF, DOCX, or TXT** file, extract its text, create embeddings, and ask questions against the uploaded material.

It's a smaller project, but it was an important practical exercise in document ingestion and retrieval-based generation.

### **06 — Sign-language recognition**
**Computer vision** · [Repository](https://github.com/faatimamir/ASL_detection)

An earlier CNN-based sign-language recognition experiment. This work introduced me to image preprocessing, model training, and evaluating a vision model on gesture classes.

---

## 🌱 **Open source, outside my own repositories**

I like working in existing codebases: understanding their conventions, finding a bounded problem, and sending a change that fits the project.

| Project | Change | Status |
|:--|:--|:--:|
| [Complydoc #323](https://github.com/complydoc/complydoc/pull/323) | Offline agent-tool guard example and docs | 🟢 **Merged** |
| [Awesome Agent Workflows #26](https://github.com/Richicinschi/awesome-agent-workflows/pull/26) | Gemini CLI adapter documentation | 🟢 **Merged** |
| [Awesome Agent Workflows #30](https://github.com/Richicinschi/awesome-agent-workflows/pull/30) | GitHub Copilot CLI adapter documentation | 🟡 **Open** |
| [BOOTH #86](https://github.com/Vedantgitbot/booth/pull/86) | Evidence comparator: support, contradiction, and neutral scores | 🟡 **Open** |
| [Elasticsearch #171214](https://github.com/elastic/elasticsearch/pull/171214) | Safer test-helper mutation behavior | 🟡 **Open** |

These are contributions to upstream projects, not repositories I maintain.

## 🛠️ **The tools I reach for**

**AI / orchestration**  
Python · OpenAI API · Gemini · LangChain · LangGraph · tool calling

**Search / retrieval**  
Elasticsearch · BM25 · FAISS · Pinecone · Chroma · hybrid retrieval · reranking

**Backend / infrastructure**  
FastAPI · Flask · Node.js · TypeScript · PostgreSQL · MySQL · Redis · Celery · Docker

**ML / computer vision**  
PyTorch · TensorFlow · Keras · scikit-learn · OpenCV · MediaPipe · Ultralytics · Hugging Face

## 🔎 **A few questions I keep asking**

- Did **retrieval** find the right source, or merely something that looks similar?
- Can someone inspect **where an answer came from**?
- What happens when a **tool, model provider, or background task** fails?
- Can I test the important behaviour without depending on a **live model call**?

Those questions tend to shape how I build.

---

**Have an interesting AI, retrieval, or backend problem?**  
[See my portfolio](https://fatima-portfolio-gamma.vercel.app/) · [Connect on LinkedIn](https://www.linkedin.com/in/faatimamir/)
