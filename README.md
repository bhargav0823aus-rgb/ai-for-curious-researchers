# AI Workshop for Researchers

A hands-on workshop for researchers and research students who want to use AI tools well, and know when not to. No machine learning background is needed, and every activity has a version without code.

## Why this workshop

Many researchers now use AI tools, or are asked why they do not. What they mostly hear is that AI will change everything, or that they should not touch it. Neither helps on a Tuesday afternoon with 400 interview answers to sort.

This workshop answers a more useful question: *how can I tell whether this answer is good enough for my work?* That needs three things.

1. **A rough idea of how it works.** Not the mathematics, but enough to see *why* a model invents things.
2. **Habits for checking.** Ask for evidence, look at the sources, and test a tool before trusting it.
3. **Clear limits.** What must not be uploaded, what must be reported, and who is responsible in the end.

Each session shows something going wrong, and then a way to notice it. I believe that a mistake you saw happen stays with you longer than a warning on a slide.

## What people take home

| Session | Time | You leave with |
|---|---|---|
| [1. How language models work](notebooks/1_how_language_models_work.ipynb) | 40 min | A tiny working language model, and a clear idea of why AI makes things up |
| [2. Prompting for research](notebooks/2_prompting_for_research.ipynb) | 40 min | A prompt that asks for evidence, and a way to check the replies |
| [3. Ask your own documents](notebooks/3_ask_your_documents.ipynb) | 50 min | A small search tool that shows its sources |
| [4. Can I trust this answer?](notebooks/4_can_i_trust_this_answer.ipynb) | 50 min | A 20-item test you can adapt to your own task |
| [5. Responsible use](responsible_use_checklist.md) | 40 min | A checklist filled in for your own project |

## A look inside the sessions

Everything below is copied from the notebooks. You can repeat it yourself.

### Session 1: a language model made of twelve sentences

![What a tiny language model knows](images/tiny-model.png)

The model reads twelve invented sentences and counts which word follows which. That is all it does. The picture shows a part of what it knows afterwards: after *found* comes *high* three times and *low* three times.

To write, it starts with *the* and picks each next word at random, where common ones come up more often. Here are two of its sentences:

> the lake study found high levels of lead .
>
> the forest study found high levels of carbon .

Both sound like results, and neither is in the text it has read. In 200 tries it wrote 98 different complete sentences, and **96 of them were not in its training data**. Nothing was broken. It did what it was built for: writing something *likely*. Nobody told it to write something *true*.

Real models use far more text and look at the whole passage, so they are right much more often. But the reason why they invent a reference is the same.

### Session 2: a prompt that can be checked

People build a prompt that asks for an exact quote with every answer and says what to do if something is missing. Then a short program checks the reply. Three replies to the same study about 24 nurses:

| Reply | What the check says | Is it right? |
|---|---|---|
| careful | No problems found | yes |
| careless | country: gives an answer without a quote. main_finding: the quote is not in the study | no, and the check notices |
| misleading | No problems found | **no**, and the check does not notice |

The third one quotes the study correctly and then claims that naps are "proven to prevent errors". The study only asked nurses what they thought. A program can check whether a quote is real. Only a reader can tell whether it was understood.

### Session 3: search first, then answer

A small search tool finds the right rule in the handbook of an invented library. It is tested with ten questions, and it finds **6 of 10**. Two examples:

| Question | Found? | Why |
|---|---|---|
| What does an overdue item cost? | yes | the rule says *overdue items cost 50 cents* |
| What is the fine for returning a book late? | no | the rule contains neither *fine* nor *late* |

It is the same question in other words. If the search misses the text, even the best model cannot answer from it. That is why the search is tested on its own.

### Session 4: the 80% trap

Two invented tools sort twenty comments about a course. Tool A gets 90% right and Tool B 80%. At first sight, both look usable. Then comes the second look:

| | Positive comments found | Complaints found |
|---|---|---|
| Tool A | 15 of 16 | 3 of 4 |
| Tool B | 16 of 16 | **0 of 4** |

Tool B says "positive" every time. It looks good only because most comments are positive, and it misses every complaint.

The session also shows how little twenty examples can prove:

| 90% right on | The true figure is probably between |
|---|---|
| 20 items | 70% and 97% |
| 200 items | 85% and 93% |

### Session 5: your own project

No code this time. Everyone fills in a checklist for something they are really working on: the data, copyright, quality, the people affected, and what to write in the methods section. "I don't know" is a good answer, because it shows whom to ask next.

## For facilitators

- [Facilitator guide](guide.md): timings, what to ask, what to watch for, and what to do when something breaks
- [Slides](slides.md): plain Markdown, which [Marp](https://marp.app) turns into a deck
- [Glossary](glossary.md) and [feedback form](feedback_form.md) to print

## How it is designed

- **You see it fail.** Each session shows an AI mistake, then a way to catch it.
- **Nothing private is needed.** All example data is invented, and nobody has to upload anything.
- **No account or key is needed.** Session 2 works with any AI tool your institution allows, or with the sample replies provided.
- **Invented examples are labelled.** The "tools" compared in session 4 are made up to teach the idea, and the notebook says so.

## Questions you might ask

**Do I have to be able to program?** No. Every session has a version on paper. In session 1, for example, people cut the twelve sentences into words and draw the next word by hand. If you can program a little, you can change the examples and see what happens.

**Why is so much of it invented?** The library, the comments and the two tools do not exist. This has two reasons. Real AI tools change every few months, and the lesson would stop working. And nobody has to upload anything or be shown in a bad light.

**Why not use a real language model in session 1?** Because nobody can look inside one. Here, everything the model knows fits on one page, and you can point at the reason for each word it writes.

**What if people know a lot already?** Give them the task of replacing the examples with public texts from their own field.

**What would come next?** A first round with a real group. After that, the timings and the questions that nobody understood would be the first things to change.

## Code map

![Every notebook and function](docs/code-map.png)

**[Read the full guide](docs/CODE_MAP.md)** to see why each step and function is there.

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
