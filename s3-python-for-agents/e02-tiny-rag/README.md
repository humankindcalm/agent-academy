# S3 E2 · Your First Tiny RAG in Python

The dinner agent reads `menu.txt`, finds the best line, answers with a citation like `[menu.txt, line 4]`, and says "I can't find that" instead of guessing.

No libraries, no API key, no cost. Plain Python 3.

**Watch:** [Agent Academy · S3 · Python for Agents](https://www.youtube.com/@HumankindCalm/playlists)

## Run it

Put `menu.txt` and `tiny_rag.py` in the same folder, then run:

```
python tiny_rag.py
```

(On a Mac: `python3 tiny_rag.py`.)

## Try it yourself

1. Ask "Is anything vegan?" and get line 4.
2. Ask "Do you have sushi?" and get an honest "I can't find that in the menu."
3. Add one new dish to `menu.txt`, save, and ask about it. The answer changes with no retraining.
4. **Stretch:** ask "Anything veggie?" It can't find it, because the words don't match exactly. Why? (Season 5 explains how embeddings fix this.)
5. **Stretch:** swap `menu.txt` for your own notes and see what it finds.

Built your own version? Share it in [Discussions → Show your build](https://github.com/humankindcalm/agent-academy/discussions).

## Official docs

- pathlib: https://docs.python.org/3/library/pathlib.html
- re: https://docs.python.org/3/library/re.html

## Source

Lewis et al. (2020), *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*: https://arxiv.org/abs/2005.11401
