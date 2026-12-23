# RAG exercise

Build a document Q&A endpoint:

- Upload PDF/text documents.
- Extract and clean text.
- Chunk with source/page metadata.
- Embed and store chunks.
- Retrieve top-k chunks for each question.
- Ask the LLM to answer only from retrieved context.
- Return source references with the answer.
- Test unanswerable questions and prompt-injection attempts in documents.
