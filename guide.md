# Facilitator guide

Five sessions, about four hours in total. Run them as a half day, or one a week.

## Timetable

| Session | Material | Minutes | Talk | Try | Discuss |
|---|---|---|---|---|---|
| 1. How language models work | [notebook 1](notebooks/1_how_language_models_work.ipynb) | 40 | 10 | 20 | 10 |
| 2. Prompting for research | [notebook 2](notebooks/2_prompting_for_research.ipynb) | 40 | 10 | 20 | 10 |
| Break | | 15 | | | |
| 3. Ask your own documents | [notebook 3](notebooks/3_ask_your_documents.ipynb) | 50 | 10 | 30 | 10 |
| 4. Can I trust this answer? | [notebook 4](notebooks/4_can_i_trust_this_answer.ipynb) | 50 | 10 | 25 | 15 |
| 5. Responsible use | [checklist](responsible_use_checklist.md) | 40 | 5 | 20 | 15 |

If time is short, run sessions 1, 4 and 5. They change behaviour the most.

## Before the day

- [ ] Run every notebook once on the computers people will use.
- [ ] Ask which AI tools your institution allows, and with what kinds of data. Put the answer on the first slide.
- [ ] Print the no-code versions: the twelve sentences (session 1), the abstract and both replies (2), the twelve rules (3) and the twenty comments (4).
- [ ] Find out what people work on, so your examples suit them.
- [ ] Pair people who code with people who do not.

## Running each session

### 1. How language models work
**Aim:** people can explain why a model makes things up.
**Ask first:** "Has an AI tool ever given you something wrong that looked right?"
**The key moment:** almost every sentence the model writes is absent from its training data. Pause here and let people react.
**Watch for:** someone concluding that all AI is useless. Our model counts word pairs. Real ones are far better, but have the same weakness.

### 2. Prompting for research
**Aim:** people leave with a prompt that asks for quotes and allows "not stated".
**The key moment:** the misleading reply passes every automatic check. Ask who can spot the problem.
**Watch for:** people pasting unpublished or personal text into a public tool. Say this before they start, not after.

### 3. Ask your own documents
**Aim:** people see that search quality limits answer quality.
**The key moment:** four of the ten test questions are missed. Ask why before you explain.
**Watch for:** the idea that RAG removes errors. It gives you sources to check. It does not check them for you.

### 4. Can I trust this answer?
**Aim:** people compare with a simple baseline and look at each label separately.
**The key moment:** ask for a show of hands on using Tool B at 80%, then run the next cell.
**Watch for:** forgetting that both tools' answers are invented. Say so out loud.

### 5. Responsible use
**Aim:** everyone fills in the checklist for a project of their own.
**How:** ten minutes alone, ten in pairs, then share the hardest question with the room.
**Watch for:** questions about policy that you cannot answer. Write them down, and send the answers later.

## If something goes wrong

| Problem | What to do |
|---|---|
| No internet | The notebooks work offline once installed. Use the no-code versions if they are not. |
| An AI tool is blocked | Use the sample replies in notebook 2. |
| One person is far ahead | Ask them to replace the example data with a public text from their field. |
| Someone is stuck on code | Move them to the no-code version. The ideas are the same. |

## Afterwards

Hand out the [feedback form](feedback_form.md) before people leave. A week later, ask one question by email: "Have you done anything differently?"
