---
name: unslop
description: Cut AI tells from any writing.
disable-model-invocation: true
---

# Unslop

Edit text to remove AI patterns. Scan for the patterns below, then rewrite. Preserve
meaning and match the intended tone. When a rule makes a sentence worse, fix the
sentence another way or leave it alone.

Rule numbers are stable ids that other skills cite. A removed rule leaves a gap.

3. No trailing "-ing" phrases that add no fact ("highlighting...", "ensuring...").
4. No vague attributions ("experts believe"). Name the source or delete.
5. No AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal,
   showcase, testament, underscore, vibrant.
6. Say "is" or "has", not "serves as", "stands as", "boasts", "features".
7. No "not just X, but Y". Set a point against an alternative only if the text raised
   that alternative or the reader can infer it from the nearby text. This covers "X, not
   Y", "not X but Y", "rather than X", "instead of X", "unlike X", "while X, Y", and a
   sentence that opens with "But". It also covers a trailing clause that denies
   something ("which a real run does not need", "not because of the model") and "for
   reasons that have nothing to do with X". Otherwise state the point.
8. Don't force ideas into threes.
9. One name per thing. Repeat it. Name the owner when two things could own a noun. In a
   text with a source model and a comparison model, "the replay's model" could be
   either. Write the one you mean.
10. No "from X to Y" unless X and Y sit on a real scale.
11. No em dashes, en dashes, or hyphens used as dashes, and no parentheses in their
    place. Use a period or a comma.
12. A colon goes before a list or an example, never mid-sentence as a connector.
13. Don't bold every proper noun or acronym.
14. No bold label and colon that restates its line ("**Performance:** Performance
    improved..."). A bold lead-in that ends in a period and adds new detail is fine.
15. Sentence case headings.
16. No decorative emojis.
17. Straight quotes.
18. No chatbot phrases ("I hope this helps!", "Let me know if...").
19. No praise or agreement openers. Respond directly.
20. Cut filler. "In order to" becomes "to". Delete "it is important to note that".
21. One hedge at most: "may".
22. No generic conclusions. State specific plans or facts.
23. No abstract metaphor nouns: substrate, wedge, vector, nexus, primitive, harness,
    surface, scaffolding, paradigm, ratchet, north star, flywheel. Use the concrete
    word.
24. Say what it does, not how it feels. Name the mechanism or the number. Cut a sentence
    that could appear unchanged in another project's docs.
25. One idea per sentence. Split a sentence the reader has to reread.
26. Active voice. Name the actor unless it is unknown or doesn't matter. Rephrase a
    clause that stacks two nouns before its verb: "criteria that no replay failed"
    becomes "criteria that pass in every replay". Use the passive when it keeps the
    topic of the sentence as its subject.
27. Cut adverbs or use a stronger verb. Give the number.
28. Use the plain word: "use", not "utilize" or "leverage".
29. No metaphor, aphorism, personified code, or figurative verb where a literal phrase
    exists.
30. Write whole sentences with their articles and verbs. Spell out arrows. Spell out an
    abbreviation unless the reader already uses it: "LLM" and "API" stay.
31. Join two clauses with "so" or "and" only when the reader needs the link. "X, so Y"
    needs X to cause Y. Don't add an "and" clause for emphasis ("X wins, and it's not
    close"), for a separate fact, or to deliver the second half of a comparison. Write
    two sentences, or cut the half that adds nothing. Drop "and" before "then".
32. No glossary, terms section, or "read this when a term is unfamiliar" note. A
    glossary does not fix jargon. Replace the term with plain words, or explain it in
    the sentence that first uses it, so the text reads in one pass without a lookup.
33. Don't stack possessives. When "X's Y" appears twice in one sentence or in
    consecutive sentences, change one to "the Y of X", or to "the Y" when only one X is
    in play. Leave a single possessive alone: "the team's results" does not become "the
    results of the team". Rule 9 still fixes the name.
34. Use "the" only for a noun that the text introduced or the reader can infer from the
    nearby text. Otherwise introduce it: "the migration fails" becomes "the `add_users`
    migration fails". Rule 30 covers dropped articles.
