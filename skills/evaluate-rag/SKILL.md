---
name: evaluate-rag
description: Evaluate a retrieval-augmented generation system when an answer omits evidence or cites the wrong source, or when comparing changes to chunking, indexing, reranking, context assembly, or generation.
---

# Evaluate RAG

1. Select questions with known supporting passages and acceptable answers. Judge answerability against evidence the requesting user can access. Include multi-passage and unanswerable questions. For permissioned corpora, test the same question as users with different access. Record the corpus snapshot, index and embedding configuration, retrieval depth, prompt, and model revision.
2. Run the normal query path. Trace candidate IDs and ranks, the final context and question, the answer, and the passage each citation resolves to. With synthetic or redacted fixtures, flag restricted passages that reach the generator or user even if the answer is accurate. Keep raw customer content out of shared reports. Count answerable cases with the required evidence in the first k candidates and in the final prompt. For multi-part questions, check coverage of each required fact.
3. Score answer correctness, citation support, and appropriate abstention separately. For a failed answerable case, retry with authorized supporting passages to isolate generation. For an unanswerable case, inspect which distractors prompted an unsupported answer and whether the system abstained. Check citation resolution independently. A reranker can score or filter its candidate pool. Missing passages must enter upstream.
4. Change one component and replay the same cases. Report counts with denominators, regressions, runtime cost or latency where relevant, and one traced failure. Reserve held-out queries for release decisions.

**Example.** The current return policy ranks second, but the answer gives an expired deadline. Inspect both the excerpts passed to the model and the citation it produced before choosing between a context-selection fix and a generation fix.
