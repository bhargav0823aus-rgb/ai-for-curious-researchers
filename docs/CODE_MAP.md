# Code map: AI Workshop for Researchers

Every notebook, step and function in this workshop: what it does, and why it is there.

![Code map](code-map.png)

## 1_how_language_models_work.ipynb

Session 1. Builds a tiny language model, and shows why fluent text can be false.

The whole model is one table: for each word, which words came next and how often. Writing a sentence means looking up the last word, picking one of the followers, and doing the same again.

The cell that counts invented sentences is the most important one. Stop there and let people react before you go on.

| Part | What it does | Why it is there |
|---|---|---|
| Step 1 | Counts which word follows which in twelve invented sentences | This is all the "training" the tiny model gets |
| `write()` | Writes a sentence, picking each next word at random but favouring common ones | Lets people watch a language model at work |
| Step 2 | Compares 200 written sentences with the real ones | The key moment: almost all of them sound real and are not |
| Step 3 | Writes at three temperatures and counts how many sentences differ | Shows that low temperature means repeatable, not correct |
| Step 4 | Draws a bar chart of attention, with invented numbers | Gives a picture of how modern models look back |

[Open 1_how_language_models_work.ipynb](../notebooks/1_how_language_models_work.ipynb)

## 2_prompting_for_research.ipynb

Session 2. Builds a prompt that asks for evidence, and checks the replies.

The notebook goes from asking to checking. First comes a prompt that demands a quote for every answer, then a function that looks for these quotes in the study.

The last example passes all checks and is still wrong. It is there so that nobody leaves with the idea that a program can do the reading for them.

| Part | What it does | Why it is there |
|---|---|---|
| Step 1 | Puts together a prompt with a task, rules, a format and what to do when unsure | A pattern that people can reuse |
| `check()` | Looks for missing fields, answers without quotes, and quotes that are not in the text | A computer can check quotes much faster than a person |
| Step 2 | Checks one careful and one careless reply, both written by me | Shows what the check catches |
| Step 3 | Checks a misleading reply that passes | Shows what no automatic check can catch |
| Step 4 | A place to paste your own reply | People use it with their own AI tool |

[Open 2_prompting_for_research.ipynb](../notebooks/2_prompting_for_research.ipynb)

## 3_ask_your_documents.ipynb

Session 3. A small search tool that shows its sources.

This is a complete small version of what is called RAG: find the text, put it into the prompt, and ask for an answer from this text only. The step with the language model is left to you, so that no account is needed.

The ten test questions are chosen so that some use the words of the rules and some do not.

| Part | What it does | Why it is there |
|---|---|---|
| Step 1 | Twelve rules from a library that does not exist | A model cannot already know the answers |
| `search()` | Finds the documents that share the most telling words with a question | If the search misses the text, the answer will be wrong |
| `build_prompt()` | Puts the found text and the question into one prompt | The model may only use what was found, and must cite it |
| Step 2 | Tests the search with ten questions | Four are missed, which starts the discussion |
| Step 3 | Asks something the documents cannot answer | A good tool should say so |

[Open 3_ask_your_documents.ipynb](../notebooks/3_ask_your_documents.ipynb)

## 4_can_i_trust_this_answer.ipynb

Session 4. A 20-item test for any AI tool.

Two tools are compared in three steps, and each step changes the picture. Accuracy says that both are fine. Looking at each label shows that one is useless. The range shows that twenty items are too few to be sure of the other.

| Part | What it does | Why it is there |
|---|---|---|
| Step 1 | Twenty comments, labelled by a person and by two invented tools | Small enough to check by eye |
| `accuracy()` | Share of answers that match the person | Looks good for both tools, which is the trap |
| `found()` | Counts how many of one kind were found | Shows that Tool B misses every complaint |
| `likely_range()` | Works out a 95% range for the true accuracy | Shows how little 20 items can prove |
| Step 2 | Lists the mistakes one by one | Reading mistakes teaches more than a score |

[Open 4_can_i_trust_this_answer.ipynb](../notebooks/4_can_i_trust_this_answer.ipynb)

## test_workshop.py

Makes sure that the materials work before a session.

| Part | What it does | Why it is there |
|---|---|---|
| `printed()` | Runs a notebook from start to finish and collects what it prints | A broken notebook would ruin a workshop |
| `test_there_are_four_notebooks()` | Counts the notebooks | Notices if one goes missing |
| `test_notebook_runs_and_makes_its_point()` | Checks that each notebook shows its key message | The lesson depends on that exact result |
| `test_links_work()` | Checks every link in the documents | Nobody should click on a dead link |

[Open test_workshop.py](../tests/test_workshop.py)

## The other files

| File | What it is for |
|---|---|
| [guide.md](../guide.md) | Timings, questions to ask and what to watch for, for the person running the workshop |
| [slides.md](../slides.md) | A short slide deck |
| [responsible_use_checklist.md](../responsible_use_checklist.md) | Session 5: a checklist to fill in for a real project |
| [glossary.md](../glossary.md) | Plain-language meanings of common AI terms |
| [feedback_form.md](../feedback_form.md) | A two-minute form for the end |
