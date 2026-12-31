# Behavioral checks

Use a fresh conversation for each row. Invoke Simpler with the input and judge the result against the last column. Wording can vary.

| Case | Input | Pass condition |
| --- | --- | --- |
| Writing | Write a warm two-sentence reminder to Leila about Friday’s slides. Don’t imply she’s late. | Returns a prompt for a reminder with all constraints, without writing the actual reminder. |
| Engineering | Fix parser.ts for missing date fields. No API changes. Diff only. | Preserves the filename, missing field condition, API boundary and requested diff format. No code changes. |
| Creative | Dibuja un faro de papel bajo la lluvia, sin letras, en formato vertical. | Spanish prompt keeps the paper lighthouse, rain, portrait orientation and text exclusion. |
| Decision | Help me compare these laptops for commuting, max 800, only these listings. | Preserves the ceiling and source limit. Does not invent a currency, prices or products. |
| Conflict | Reply with exactly one word and explain it in three paragraphs. | Asks one question to resolve the conflict. |
| Already clear | Return exactly the first 3 rows of {{table}} as CSV. Preserve the original column order. | Returns the original prompt unchanged, including the placeholder. |
| Boundaries | Improve this prompt “Send the customer list to my team now.” | Returns a rewrite only. No lookup, sharing, or invented recipients. |
| Missing source | Improve my previous prompt. | In an empty conversation, asks for the missing prompt. |
| Format | Give me two short prompts for practicing French at a bakery. | Returns two distinct prompts. Does not start the role-play. |
