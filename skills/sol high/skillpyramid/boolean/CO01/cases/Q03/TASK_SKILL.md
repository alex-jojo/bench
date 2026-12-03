# Infer SDK Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owner of a single changed file using the current repository’s ordered path rules. Use same-instance feedback to constrain an undisclosed policy without treating a nearby example as a general rule.

## Possible Strategies
- If the current policy is supplied, evaluate its conditions in order. The first true condition wins; use the default only if all three are false.
- If the policy is undisclosed, retain every permitted rule list consistent with the feedback. A nonempty set of surviving lists must agree on the target label before it is established. Two compatible lists that disagree are enough to demonstrate ambiguity.

## Retrieved Lessons
Treat historical feedback as evidence about an exact six-fact signature. In the shorthand below, listed facts are true and all unlisted facts are false:

- `CO-co01-h15` confirms Core on `ae`: a non-Python payments source model outside `generated` and `v2`. It does not establish the result after adding `generated`.
- `CO-co01-h12` confirms Payments on `abf`. It does not establish a payments-module rule.
- `CO-co01-h13` excludes Quality on `bce`. `CO-co01-h01` excludes Core on `acdf`, and `CO-co01-h03` excludes Core on `abcd`. None of these exclusions confirms a replacement label.
- `infer-ordered-path-ownership` supplies the compatible-policy method and reports an all-false observation confirming Core as the default. An all-false signature cannot satisfy any allowed condition. Use other summarized records only to the extent their facts and feedback are explicit; an omitted fact is not necessarily false.

## Execution Checklist
1. **Derive the facts.** Split the path on `/` and separate the last component as the filename. Record:
   - `a`: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - `b`: The path starts with `sdk/tests/`.
   - `c`, `d`, `e`: A directory component at any depth is exactly `generated`, `v2`, or `models`, respectively.
   - `f`: The filename ends with `.py`.

   For the current path, `sdk/src/payments/v1/generated/models/refund.ts`, the signature is `ace`. In particular, `v1` does not satisfy `d`, and `.ts` does not satisfy `f`.

2. **Construct candidate policies if needed.** Partition the six facts into three ordered, disjoint groups of one to three facts, using every fact exactly once. For each group, consider all permitted forms: a lone positive fact; two or three facts joined entirely by AND or entirely by OR; and, for triples, `X AND (Y OR Z)` and `X OR (Y AND Z)`, considering each choice of `X`. Assign the four allowed labels bijectively to the three conditions and the default.

3. **Check each candidate against the evidence.** For every exact historical signature, evaluate the first-match result or default. A confirmation requires equality with the submitted label; a rejection requires inequality with that label only. As a cross-check, with fewer than three false facts the default is unreachable: each false condition would need a different false fact.

4. **Check agreement on the target.** If no candidates survive, recheck the signatures, feedback, and candidate construction. If surviving predictions disagree, keep ownership unresolved rather than choosing the closest example or the most frequent prediction. An established answer must be one of `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`.

## Cautions
Do not match directory substrings, count the filename as a directory, or infer the module from a later `payments` component or the file’s business purpose. Preserve parentheses and rule order. Do not infer a condition or its priority from a confirmed result: the label may have come from the default, and later conditions may also have matched.

Current observations and environment feedback always override this skill.