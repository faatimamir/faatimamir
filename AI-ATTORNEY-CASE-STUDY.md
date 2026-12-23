# AI Attorney: A technical case study

**Domain:** Pakistani legal research and document drafting  
**Role:** AI Engineer at FireFly Tech Solutions  
**Live product:** [aiattorney.com.pk](https://www.aiattorney.com.pk/)

## Overview

AI Attorney is an AI-assisted legal research and drafting platform focused on Pakistani law. It helps users explore legal questions, retrieve relevant legal materials, and prepare structured legal documents.

The work described here covers the AI and backend engineering behind the product. The production source code and proprietary data are not published in this repository; this document is a public technical overview.

## Engineering problem

Legal questions often require more than a fluent answer. A useful system must retrieve relevant legal authorities, distinguish supporting material from less relevant results, preserve the connection between claims and sources, and present the result in a form that users can inspect.

The engineering challenge is therefore a combination of:

- Retrieval across a large, domain-specific legal corpus.
- Combining lexical and semantic search so that exact legal terminology and conceptual similarity both matter.
- Ranking retrieved material before generation.
- Grounding generated answers in retrieved authorities and exposing citations.
- Supporting both conversational research and document-drafting workflows.

## System architecture

At a high level, a request moves through these stages:

1. **Query understanding and routing** — identify the user's intent and determine whether the request needs case-law retrieval, legislation retrieval, document assistance, or general conversational handling.
2. **Retrieval** — search relevant legal collections using a combination of lexical and vector-based retrieval.
3. **Candidate fusion and ranking** — combine retrieval signals, then apply reranking to improve the relevance of the material passed to the language model.
4. **Context construction** — prepare the selected legal passages and source metadata for generation.
5. **Grounded generation** — generate a response that uses the retrieved material and keeps citations connected to their sources.
6. **Delivery** — stream the response to the application and support follow-up conversation.

```mermaid
flowchart TD
    A[User question] --> B[Query understanding and routing]
    B --> C[Legal source selection]
    C --> D[Hybrid retrieval]
    D --> E[Candidate fusion and reranking]
    E --> F[Context and citation assembly]
    F --> G[LLM response generation]
    G --> H[Stream answer with source references]
    H --> I[Follow-up or drafting workflow]
```

This is a conceptual view of the workflow, not a deployment diagram or a complete representation of the proprietary implementation.

## Retrieval and ranking

The retrieval layer combines complementary methods:

- **Lexical retrieval:** Elasticsearch and BM25 help find exact terms, phrases, legal provisions, case names, and references.
- **Semantic retrieval:** vector search helps find conceptually related material when the wording of a query differs from the source text.
- **Hybrid retrieval:** lexical and semantic candidates are combined so that neither exact matching nor semantic similarity is used in isolation.
- **Reranking:** a cross-encoder or reranking service scores candidate passages for their relevance to the original question before context is assembled.

The system uses separate legal collections for different source types, allowing retrieval to be routed according to the question rather than treating every document as interchangeable.

## Grounded answers and citations

For legal research, a response needs to be traceable to the material used to produce it. The answer workflow therefore treats retrieved sources and their metadata as part of the response, rather than generating an answer first and attaching unrelated references afterward.

The product is designed to:

- Return source references alongside relevant legal explanations.
- Keep retrieved authorities available for inspection.
- Use source relevance during context selection.
- Support follow-up questions within a conversation.

Citations improve inspectability, but they do not replace legal review. Users should verify the cited authority and its applicability to their facts.

## Backend and application engineering

The AI workflows are supported by backend services and infrastructure for:

- API-based communication between the application and AI services.
- Streaming model responses.
- Conversation continuity and follow-up requests.
- Background processing for longer-running tasks.
- Search and data services.
- Containerized deployment and service maintenance.

The implementation uses Python-based AI services alongside backend application components and supporting infrastructure. The exact production configuration is intentionally not published here.

## Product workflows

AI Attorney supports two related workflows:

**Legal research assistant**

Users ask questions about Pakistani law and receive explanations supported by retrieved legal materials and citations.

**Legal drafting assistant**

Users provide drafting instructions or relevant context and receive structured document drafts. The drafting workflow is intended to assist preparation; generated documents require review before use.

## Engineering considerations

Some of the main design considerations in this type of system are:

- **Retrieval quality:** legal terminology, abbreviations, citations, and wording variations make search evaluation important.
- **Source separation:** case law and legislation have different structures and should be retrieved with appropriate routing.
- **Ranking quality:** relevant sources should be prioritized over merely similar-looking passages.
- **Grounding:** generated claims should remain connected to retrieved material.
- **Latency:** retrieval, reranking, and generation must be balanced to keep interactive workflows usable.
- **Operational reliability:** streaming, background tasks, caching, and service monitoring matter in a production application.
- **Reviewability:** legal outputs need clear sources and human verification.

## My contribution

As an AI Engineer at FireFly Tech Solutions, my work has focused on the AI and backend engineering involved in the product, including:

- Designing and improving retrieval-augmented generation workflows.
- Working on hybrid search, retrieval routing, and reranking.
- Improving source-grounded answer generation and citation handling.
- Integrating LLM APIs with backend services.
- Supporting streaming, conversation handling, and production deployment.
- Maintaining and improving the AI application as its workflows evolve.

## Technology areas

Python · FastAPI/Flask · Node.js · Elasticsearch · BM25 · FAISS · Vector search · Cross-encoder reranking · OpenAI APIs · LangChain/LangGraph · Redis · Celery · SQL · Docker

*This list describes technologies used across the engineering work. It is not a claim that every component participates in every request path.*

## Links

- [Live application](https://www.aiattorney.com.pk/)
- [My GitHub profile](https://github.com/faatimamir)
- [Portfolio](https://fatima-portfolio-gamma.vercel.app/)
- [LinkedIn](https://www.linkedin.com/in/faatimamir/)

---

*This case study is a high-level description for portfolio and engineering discussion. It excludes proprietary source code, private datasets, credentials, customer information, and internal deployment details.*
