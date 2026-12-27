# KnowledgeFlow | AI Fluency project plan

**Course outcome** — A technical design and implementation plan for a PDF question-answering assistant. Build the application after the course.

Students, developers and small businesses should be able to ask questions about lengthy documents, check answers against source pages and see when the documents lack evidence. A first use case is checking Week 2 responsibilities in a WorldForge handbook.

## One hour of design work across the remaining lessons

| Minutes | Deliverable | Division of work |
|---|---|---|
| 5 | Problem statement | You choose the user and problem. AI drafts a concise statement. |
| 5 | Objectives | You define success. AI flags ambiguous goals. |
| 10 | Requirements | Together define upload, questions, citations and missing information behavior. |
| 10 | Architecture | AI sketches data flow. You check dependencies and tradeoffs. |
| 5 | Technology choices | AI compares options. You confirm resource constraints. |
| 10 | Delegation plan | Agree on drafting, testing and review responsibilities. |
| 10 | Evaluation | AI proposes cases. You check expected answers against the PDF. |
| 5 | Ethics | You verify document permissions, privacy and accountability. |

## Design to evaluate

Extract PDF text with PyMuPDF, keep page references, split text into chunks and embed them using Sentence Transformers. Store vectors in ChromaDB. Retrieve relevant passages for each question and give them to a language model with instructions to cite supporting pages or report insufficient evidence. Use Python, FastAPI and Streamlit. Model selection remains open.

**Proposed checks** — Ask one question with a clear answer, one with no answer and one with conflicting evidence. Check the cited passages yourself. Record any unsupported claims. Use sample documents authorized for testing.

## Implementation after the course

Estimated ten-day sequence. Adjust based on available time.

1. Set up Python and FastAPI.
2. Extract and split PDF text.
3. Embed and index passages.
4. Connect retrieval and generation.
5. Add citations and handling for missing evidence.
6. Build the Streamlit interface.
7. Evaluate answers and add Pytest coverage.
8. Configure Docker and GitHub Actions.
9. Deploy a test version.
10. Document the project on GitHub and prepare an interview walkthrough.
