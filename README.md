# AI for Curious Researchers

A hands-on workshop for researchers and research students who want to use AI tools well, and know when not to. No machine learning background is needed, and every activity has a version without code.

## What people take home

| Session | Time | You leave with |
|---|---|---|
| [1. How language models work](notebooks/1_how_language_models_work.ipynb) | 40 min | A tiny working language model, and a clear idea of why AI makes things up |
| [2. Prompting for research](notebooks/2_prompting_for_research.ipynb) | 40 min | A prompt that asks for evidence, and a way to check the replies |
| [3. Ask your own documents](notebooks/3_ask_your_documents.ipynb) | 50 min | A small search tool that shows its sources |
| [4. Can I trust this answer?](notebooks/4_can_i_trust_this_answer.ipynb) | 50 min | A 20-item test you can adapt to your own task |
| [5. Responsible use](responsible_use_checklist.md) | 40 min | A checklist filled in for your own project |

## For facilitators

- [Facilitator guide](guide.md): timings, what to ask, what to watch for, and what to do when something breaks
- [Slides](slides.md): plain Markdown, which [Marp](https://marp.app) turns into a deck
- [Glossary](glossary.md) and [feedback form](feedback_form.md) to print

## How it is designed

- **You see it fail.** Each session shows an AI mistake, then a way to catch it.
- **Nothing private is needed.** All example data is invented, and nobody has to upload anything.
- **No account or key is needed.** Session 2 works with any AI tool your institution allows, or with the sample replies provided.
- **Invented examples are labelled.** The "tools" compared in session 4 are made up to teach the idea, and the notebook says so.

## Code map

![Every notebook and function](docs/code-map.png)

Orange boxes are the notebooks, and the blue box is the test that checks them. **[Read the full guide](docs/CODE_MAP.md)** for what every step and function does, and why it is there.

## Run it

Open the notebooks in Google Colab, or on your own computer:

```bash
pip install -r requirements.txt jupyterlab
jupyter lab
```

The notebooks are tested by running each one from start to finish:

```bash
pip install pytest
python -m pytest
```

## Status

The materials are complete, but the workshop **has not been run with a group yet**. The timings are estimates. Feedback from a first session would improve it, so please open an issue if you try it.
