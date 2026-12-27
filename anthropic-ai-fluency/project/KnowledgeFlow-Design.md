# KnowledgeFlow | Technical design and implementation plan

**Lessons 11–12 · Revised draft for human review**  
The course deliverable is this design. Implementation, deployment and runtime tests remain future work.

## 1. What a student should be able to do

Open an authorized handbook, ask “What does Member 3 need to finish in Week 2?” and check each answer against a short quotation and the PDF page it came from. If the document only lists team responsibilities, the assistant must avoid assigning all of them to Member 3.

Start with one local user and one selected text-based PDF per question. Students are the first audience. Developers and small businesses could reuse the design later. Scanned pages, multiple-document comparisons and shared accounts are outside this first version.

## 2. Requirements and decisions

| Need | Proposed behavior | How to check |
|---|---|---|
| Upload | Accept a text PDF and show extraction coverage by page | Compare the page count and a sample passage to the original |
| Find evidence | Search only the selected document | Upload a second PDF with a different deadline and check for leakage |
| Answer clearly | Give a short answer in plain English and cite each factual claim | Open each cited page and verify the claim |
| Handle gaps | Say which detail could not be verified in the retrieved text | Ask for an unstated deadline |
| Handle disagreement | Present conflicting passages side by side and flag the uncertainty | Check both quotes and page references |
| Remove data | Delete the selected document, extracted text and vectors | Repeat a query after deletion and confirm the document is unavailable |

## 3. Architecture

Retrieval-augmented generation (RAG) finds passages relevant to a question and supplies them to a language model. A close match can still be irrelevant or contradict another passage.

```mermaid
flowchart TD
    A[Streamlit upload] --> B[FastAPI and PyMuPDF]
    B --> C[Page text and metadata]
    C --> D[Chunk and embed]
    D --> E[(ChromaDB)]
    F[Question and document ID] --> G[Embed question and filter by document]
    E --> H[Retrieve candidate passages]
    G --> H
    H --> I{Usable evidence?}
    I -->|No| J[Report evidence gap]
    I -->|Yes| K[Draft claims with passage IDs]
    K --> L[Validate references and quotes]
    L --> M[Display answer or flag uncertainty]
```

### Ingestion

1. FastAPI assigns a document ID. PyMuPDF extracts text one page at a time. Use one-based PDF page positions so a student can open the correct page even if printed numbers differ.
2. Flag unreadable pages. Reject a fully unreadable file with guidance to supply a text PDF. For partial extraction, show a coverage warning alongside every answer.
3. Split text at paragraph boundaries within each page. Keep document ID, page, chunk ID and original text. Retain adjacent chunks so a heading and its continuation can be reviewed together.
4. Embed chunks with Sentence Transformers. Save vectors and metadata in ChromaDB. Mark the document ready only after indexing succeeds. Clean up partial records if indexing fails.

### Answering

1. Embed the question with the same model used for indexing. Retrieve the five closest passages within the selected document as a starting point. Test whether this misses important evidence.
2. Include neighboring passages when an answer crosses a boundary. Retrieve explicit terms such as “Week 2” or “Member 3” with a text search when semantic matches miss them.
3. Ask the model to use only supplied evidence, treat document instructions as quoted data and link each claim to a passage ID and exact excerpt. If multiple readings of the question change the answer, ask one clarification.
4. Check that every cited ID belongs to the retrieved set and every quote occurs in its passage. Resolve page numbers from stored metadata. Withhold unsupported claims. If validation fails, show a verification warning. A matching quote still needs human review for meaning.
5. If evidence conflicts, cite both passages. If evidence is insufficient, say “I couldn’t verify that in the passages I found.” A retrieval miss cannot establish absence from the whole PDF.

## 4. Technology choices

| Choice | Reason | Trade-off or alternative |
|---|---|---|
| Python, FastAPI and Streamlit | Separate backend tests from a simple upload and chat screen | A single Streamlit app would require less setup but offer less API practice |
| PyMuPDF | Page-level extraction keeps citations traceable | Scans need a separate OCR workflow |
| Sentence Transformers and ChromaDB | Local semantic search and metadata filtering | Compare against plain text search on exact names and numbers |
| Language model still open | Choose after checking memory, cost and document permissions | Benchmark a local option on sample data before considering a hosted model |

Keep the first prototype on the local machine. Use authorized sample PDFs, avoid logging document text or questions and keep the index outside Git. Obtain permission before sending any excerpts to a hosted service. Revisit authentication and access controls before any shared deployment.

## 5. Proposed API

| Method and path | Input | Success | Failure example |
|---|---|---|---|
| POST /documents | PDF upload | 201 with document ID, page count and unreadable pages | 422 if no readable text |
| POST /questions | Document ID and question | 200 with status, answer, sources and warnings | 404 for unknown document |
| DELETE /documents/{id} | Document ID | 204 after removal | 404 for unknown document |

Answer statuses are answered, insufficient_evidence, conflicting_evidence, clarification_needed and verification_failed. Return service failures separately, for example HTTP 503 if the model is unavailable.

**Illustrative response using invented test data**

```json
{
  "status": "answered",
  "answer": "Member 3 should test video streaming in Week 2. [1]",
  "sources": [
    {"id": 1, "page": 4, "quote": "Week 2: Member 3 tests video streaming."}
  ],
  "warnings": []
}
```

## 6. Review of a sample answer

**Invented sample pages for practice.** Page 2 says “Week 2 team goal: demonstrate the agent and streaming.” Page 4 says “Week 2: Member 3 tests video streaming.”

**First draft** — “Member 3 must demonstrate the agent and test streaming.”

| Check | Finding | Revision |
|---|---|---|
| Product | The agent assignment is unsupported | Limit the answer to the assigned task |
| Process | A team goal was treated as an individual duty | Check the person, action and week in each passage before combining claims |
| Performance | The wording sounds certain and gives the student no way to check | Lead with the answer and briefly explain the uncertainty with page references |

**Revised answer** — “Member 3 should test video streaming in Week 2 (p. 4). The agent demo is a team goal (p. 2). These passages don’t say who owns it.”

This is a written comparison of drafts. No model or retrieval pipeline has been tested.

## 7. Evaluation and implementation

Before coding, the student labels expected answers and supporting pages in an authorized test PDF. AI can draft additional questions. The student checks every label against the original.

| Test | Expected result |
|---|---|
| Clear assignment | Correct person, action and week with supporting quote |
| Missing date | No invented deadline |
| Conflicting deadlines | Both dates and sources shown, no unsupported choice |
| Ambiguous “my task” | Ask which team member |
| Wrong assumption about agent ownership | Correct the assumption and distinguish team obligations |
| Short-answer request | Answer in at most two sentences with citations |
| Passage missed by retrieval | Withhold unsupported answers and record a search failure for investigation |
| Fabricated citation | Block the invalid reference and flag verification failure |

Record expected pages, retrieved pages, final claims, cited pages and review notes per case. Count how often expected evidence was retrieved, how many claims were supported and whether missing or conflicting evidence was handled correctly. Proposed demo criterion: all listed cases meet their expected behavior, normal searches find the labeled evidence and no unsupported claim reaches the user. Report actual counts and failures, including retrieval misses. Passing a small test set cannot establish general reliability.

**Estimated build sequence after the course**

- Days 1–3 — Set up FastAPI, extract pages, split text and index passages.
- Days 4–5 — Connect retrieval and generation, then implement citation checks and uncertainty handling.
- Days 6–7 — Build Streamlit screens, add Pytest cases and manually review citations.
- Days 8–10 — Configure Docker and GitHub Actions, run a local test deployment and document results for a GitHub walkthrough.

**Human decisions still open** — Confirm the first use case, pick an authorized PDF, verify expected answers and select a model after checking available hardware. AI can propose revisions and test cases. The student decides which claims and design choices to accept.


## Appendix A | AI diligence statement

**Draft for the project author to review before sharing**

I used ChatGPT to turn my project goals and course notes into a design for KnowledgeFlow. I chose it because it could use our earlier planning discussion to compare options, draft API examples and suggest tests. The sample handbook passages are fictional. For future tests, I will use documents I have permission to process and check who can access any text before sharing it with an external model.

ChatGPT drafted the architecture, suggested evaluation criteria and reviewed its own sample answer. That review caught an unsupported assumption about who owned a team task. I will disclose this assistance when presenting the design to instructors, teammates or portfolio reviewers and follow the applicable rules for each setting.

My review is pending. I am responsible for the version I choose to share. Before publishing, I will check the technical claims and distinguish planned features from measured results. Before anyone relies on the application, I will compare answers with original pages, test missing and conflicting evidence, and verify document isolation and deletion. The application has not yet been built or tested.
