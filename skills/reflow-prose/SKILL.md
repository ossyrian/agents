---
name: reflow-prose
description: Restructure explanatory writing so it reads as one argument, then unslop it.
disable-model-invocation: true
---

# Reflow prose

Revise the text the user names. If they name none, revise your last message, or the
document you last wrote.

You wrote it with the data, the schema, the source documents and your own derivation in
context. The reader has only the page. Your typical faults are compression, exactness
about the wrong thing, and references to work that the reader never saw.

1. Write down what the document is, who reads it and what they know, and the question
   they bring. List the argument of each section as numbered steps, one claim each. Each
   step must follow from the one before it.
2. Rewrite from that list, against the rules below.
3. Apply the rules in `../unslop/SKILL.md`.
4. Keep every fact and number. Edit a file in place. Otherwise reply with the revised
   text.

## Where the examples come from

All examples are from one document: a report for internal stakeholders on a batch of
replays. A replay reruns a recorded AI agent run, called the source run, with a
different model. A simulator answers the tool calls. The report compares the model that
each business process uses with DeepSeek, on correctness and cost. The readers know the
customers and the business processes. They do not know the replay system, its database,
or how the writer computed a figure. Their question: is DeepSeek good enough, and how
much cheaper is it?

Each bad example is a line that an LLM wrote and the reader rejected. Each one is fluent
and true.

## Rules

1. Lead with the claim. Do not lead with the first premise of your derivation.
   - Bad, first sentences of the cost section: "Each model turn sends the whole
     conversation again. The model provider stores input it has seen in the last few
     minutes, and bills that repeated input at a discount."
   - Good: "Counted with cache discounts, replays look cheaper than real runs. A model
     re-reads its whole conversation on every turn. Model providers bill input they have
     seen in the last few minutes at a discount."
   - Why: the reader opened a section on cost and met a fact about model turns. Nothing
     told them why it matters. You wrote the steps in the order you worked them out.

2. Do not write a caption as the formula that produced the value.
   - Bad: "Failed replays out of the replays where the criterion applied. The other
     criteria passed, or did not apply, in every replay." "Billed cost applies that
     discount. It is what the calls cost." A cell that reads "5.75 of 4.54".
   - Good: "Each cell counts the replays that failed one criterion, out of the replays
     where that criterion applied." "Billed cost includes cache discounts. It is what a
     model provider charged." A cell that reads "$5.75 vs $4.54".
   - Why: the bad lines are exact. They leave out the subject, the unit and the thing
     counted, because you already know them.

3. Label what the reader finds. Do not label it with the query, the column, the enum
   value or the id.
   - Bad: the heading "Criteria that failed in at least 1 replay". The column "Start".
     The status "limit reached". The business process "439". The contents entry
     "Averages per business process" for a table of means, medians and counts.
   - Good: "Where the replays failed a criterion". "Started at turn, of source". "Out of
     turns". "WLTH to INST cross serve identification". "By business process".
   - Why: the first heading is the filter you ran. It is true of the table and tells the
     reader nothing about why to read it.

4. Cut a sentence that narrates the table, and cut a finding that the document does not
   support or use.
   - Bad, above the results table: "One row per business process and model. Each cell is
     the mean of its replays, with the median in brackets. The start point moves these
     numbers as much as the model does."
   - Good: no paragraph. The column header reads "Correctness, mean / median".
   - Why: the headers can carry the first two sentences. The third is a claim that you
     saw in the data. The report shows no figure for it and never returns to it.

5. An explanation states what a setting does to the result. Text that sounds like
   deduction is not an explanation.
   - Bad, asked why replays start at several points in a source run: "A replay judges a
     model against what its source run did, which assumes that the path of the source
     run is the right one. Over a whole run, the assumption holds the model to every
     step of the source run. Over one chunk, it holds the model only to the steps in
     that chunk."
   - Good: "The longer a replay runs, the more answers the simulator invents. Those
     answers may drift from what the business process needs. A replay that starts at 0%
     tests the model on the whole job. It also runs for the most turns, so it collects
     the most drift. A replay that starts later takes more of its history from the
     source model, so it shows less of the model under comparison. It runs for fewer
     turns, so it collects less drift."
   - Why: the bad version paraphrases the gist of a design document. Its matched pair of
     sentences sounds like logic. A replay does not judge anything, and the text ignores
     the real start points of 0%, 50%, 66% and 75%. Write from the real configuration.
     Check each verb and its actor against the system.

6. Say each point once. A new frame is not a new point.
   - Bad: one paragraph explains the cache discount. The next opens "Replay figures look
     cheaper when the discount is counted, for two reasons" and explains it again.
   - Good: one paragraph.

7. Give a claim, then its figures. Do not stack figures inside the claim.
   - Bad: "deepseek-v4-1-flash was as correct as the source models when it finished, 90%
     against 90%, for 68% less per replay at full price."
   - Good: "When DeepSeek finished a replay, it was as correct as the source models. Its
     replays also cost much less." Each figure follows in its own sub-bullet.

8. Define a term before the first sentence that depends on it.
   - Bad: two bullets use "drift", and the paragraph after them defines it.
   - Good: the definition comes before the bullets.

## Revising

9. A correction to one sentence is a report about a habit. Find every other instance of
   it in the document and fix them in the same pass.
10. Re-read from the top after every insert. A definition that you add in a later edit
    lands where the edit happened.
11. When you delegate a rewrite, give the reader, the argument outline, the terms that
    must not change, and the instruction to keep every fact and number. Afterwards,
    compare the facts and numbers before and after, and check each kept term against how
    the document defines it.
