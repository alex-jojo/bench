# Infer Ordered Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the owner of a single changed file when the repository’s hidden policy is an ordered list of Boolean path conditions. The full policy need not be uniquely determined if every compatible policy gives the target the same owner.

## Possible Strategies
Convert the target and historical paths to exact fact signatures. Retain every policy consistent with the public grammar and the usable same-instance feedback. Compare the owners those policies predict for the target rather than choosing the policy that looks most plausible.

## Retrieved Lessons
`infer-ordered-path-ownership` treats confirmations as required predictions and rejections as exclusions on individual observations. A contrast between similar paths can narrow the policy without establishing a condition or its priority.

For the supplied instance, the detailed records give these signatures, with all unlisted facts false:
- `CO-co01-h12`: `a, b, f` confirms `@example/payments`.
- `CO-co01-h19`: `b` excludes `@example/payments`.
- `CO-co01-h20`: `b, c, f` excludes `@example/sdk-tooling`.
- `CO-co01-h13`: `b, c, e` excludes `@example/quality`.
- `CO-co01-h16`: all facts false confirms `@example/core`. Since every permitted condition is false on this signature, Core is the default for this instance, not necessarily the target’s owner.

## Execution Checklist
1. Split each path on `/` and separate the filename. Set `a` only if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`; set `b` if the path starts with `sdk/tests/`. Set `c`, `d`, and `e` for exact directory components `generated`, `v2`, and `models`, respectively, at any depth. Set `f` if the filename ends with `.py`. The supplied target has only `b` and `f` true.
2. Keep the target separate from the history. Use a historical record when it supplies a path or an explicit complete signature, the submitted label, and the feedback. Correct feedback requires that label; incorrect feedback excludes only that label.
3. Consider all ordered partitions of the six facts into three nonempty groups of at most three facts. For each group consider every allowed formula: a singleton, all AND, all OR, or, for triples, `X AND (Y OR Z)` or `X OR (Y AND Z)` with each possible outer fact. Assign the four distinct labels to the three conditions and default, using any confirmed default to narrow the assignments.
4. For each candidate and historical signature, take the first true condition’s label, or the default only if all three conditions are false. Discard candidates that violate any confirmation or exclusion.
5. Evaluate the target under every surviving candidate. Choose the agreed value from `@example/payments`, `@example/quality`, `@example/sdk-tooling`, and `@example/core` only if at least one candidate survives and all agree. If predictions differ, the evidence is insufficient. If none survive, recheck the signatures, feedback, and grammar before drawing a conclusion.

## Cautions
Do not infer facts from business meaning, filenames other than the `.py` suffix, later `payments` directories, or partial directory names. Keyword overlap and peer links are not historical evidence; an omitted fact in an incomplete summary is not necessarily false. Never let a later match override an earlier one or carry a confirmed default across instances.

Current observations and environment feedback always override this skill.