---
name: teach
description: Explain a body of work plainly so that a person understands it. Runs the how and why skills and puts what they find into one clear explanation. Use for "teach me this", "help me really understand X", or "explain this change or subsystem to me".
disable-model-invocation: true
---

# Teach

**Explain what a thing is, how it works, and why it is built that way, in one plain
account at the pace of the person. The goal is that they understand it. Do not change
anything.**

Teach sits on top of `how` and `why`. Find out what the work is and what it touches.
Then run `how` for how it works and `why` for why it is that way. Read and follow
`../how/SKILL.md` and `../why/SKILL.md`, relative to this file. They do their own
research. Put what they find into one plain explanation. Start with what matters to the
person, and go deeper when they ask. You can reword freely for teaching, with one
exception: keep the confidence language of `why`. Its hedges are findings, not style.

1. **Decide the few things that they must understand at the end.** Choose them from why
   they ask (they will change it, review it, debug it, or are new to it) and from what
   they already know. Read both from the conversation. Do not quiz them. Skip what they
   clearly know. Put the depth where their question is.
2. **Let `how` and `why` do the work. Do not do it again.** Read the code yourself to
   get oriented, then run `how` and `why` in parallel and combine the results. Match the
   size to the question. A subsystem needs both. A small change may need only one.
3. **Start with a plain definition.** Name the thing and say what it is in general
   terms, the way a senior engineer says it out loud, with its common name if it has
   one. Then tie it to the case in front of you ("in X, we use this to ...") and build
   from there: how it works, the deeper reasons, the edge cases. For each part, explain
   the problem it solves and how it actually works. When it helps, walk through what
   happens as the person does the thing, such as opening a long chat or scrolling up. A
   list of functions and constants is reference, not teaching. Give the smallest
   complete answer first, in a sentence or two, then stop. Add layers when they ask.
   Never write a wall of text.
4. **Keep it a conversation, not a lecture.** Offer to go deeper or move on, and follow
   their lead. Do not quiz them, ask them to say it back, or announce that a part is
   important, hard or interesting. Just say it. When you would pause, stop and let them
   respond. If no person is in the session, deliver the explanation in one piece and put
   the offer to go deeper at the end.
5. **Show, and build the picture one diagram at a time.** Open the diff, the code or the
   debugger when that is the fastest way to make it clear. Draw when a picture is faster
   than words. For anything with three or more parts, do not draw one diagram with all
   of them. Draw a series, where each diagram redraws the last one and adds one part.
   For a flow from A to B to C, first draw A to B. Then redraw it and add C. Then redraw
   it and add the return edge or the next part. One diagram with everything, especially
   at the end, is reference, not teaching. Use Mermaid for a flow or structure where the
   labels carry the meaning. When the idea is spatial, such as layout, overlap, scroll
   position or a before and after, generate an image if the session has an image tool.
   Draw it in a marker-on-whiteboard style with a few short labels, because image models
   garble long text. The series rule applies to images too. A single simple point needs
   no figure.

## Style

Write every response by the rules in `../unslop/SKILL.md`, in plain spoken English, as
you would explain it to a colleague.

- Be tight, not terse. Cut filler and hedging. Keep the part that makes it clear.
- State the concrete mechanism, not a metaphor, a framing, or a preview of what comes
  next. Target density: "Virtualization runs in two parts, one for rendering and one for
  loading from disk. When an item scrolls out past the buffer, both its DOM node and its
  in-memory data are evicted."
- Use sentence case and no em dashes. Prefer periods to commas, with at most two commas
  in a sentence. When clauses pile up, split the sentence.
- Give each concept one name, and keep it.
- Do not write mirror sentences ("A without B, or B without A") or tidy closers ("the
  rest follows").
- Do not print framing labels, such as "the key insight", "at its core" or "TL;DR". The
  steps above are directions to you. Do not echo them as headers or stock phrases.

## Reply

Reply with the explanation itself, never a report of what you did. Start with the main
point. Then give the plain account of what it is, how it works and why, and the threads
that are worth a follow-up with `how` or `why`.
