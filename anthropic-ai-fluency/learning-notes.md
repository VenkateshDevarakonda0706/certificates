# Practical notes on AI collaboration

## How a model answers

Pre-training teaches patterns through prediction. Fine-tuning can improve instruction following. During inference, a language model generates tokens using its learned parameters and available context. A fluent answer can still contain errors. A limited context window can also leave important details out.

Retrieval-augmented generation (RAG) supplies passages from external sources. I need to evaluate both retrieval and the answer. If the system misses a page, I cannot conclude that the whole PDF lacks the information.

## How I would improve a prompt

I use six techniques when needed. I give background, show an example, specify constraints, divide the task into steps, ask for checks before answering and choose a useful role or tone.

**First draft**

> Summarize the handbook.

**Revised prompt**

> Act as a concise study assistant. I need my Week 2 duties as Member 3. Find passages naming my role and compare them with the team goals. Check that each duty belongs to me before answering. Use only the supplied pages. Give one bullet per duty in the format “Task — PDF page”. Flag uncertain assignments separately.

## How I would check the result

1. **Product** — Does the original page support each statement?
2. **Process** — Did the answer distinguish team duties from individual duties?
3. **Performance** — Was the response concise and clear about uncertainty?

If the answer mixes up responsibilities, I would point out the specific claim, ask for separate sections and check the revised answer against the source again.
