# Infer CODEOWNERS from a File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify a single changed file under the current repository instance’s ordered ownership policy. Establish an owner only when the supplied policy or every compatible inferred policy returns the same allowed label.

## Possible Strategies
- **Apply a supplied policy directly.** Evaluate the three conditions in order. The first true condition wins; use the default only when all three are false.
- **Infer from feedback when the policy is hidden.** Convert each historical observation into a constraint on its exact six-fact signature. Retain all legal policies that satisfy those constraints, then compare their predictions for the target. The owner can be determined even if the policy itself is not unique.

## Retrieved Lessons
The `infer-ordered-path-ownership` skill supplies the agreement test: keep every compatible policy, not just the first plausible one. A confirmed all-false observation identifies the default because every permitted condition uses only positive facts. Since conditions use disjoint facts, each false condition needs a different absent fact. With two absent facts, the default is unreachable; with one absent fact, the winner must be the first or second condition.

The retrieved records illustrate how to preserve the distinction between confirmations and exclusions. In the signatures below, bits are ordered `a b c d e f`, with `1` meaning true:
- **CO-co01-h13:** `011010` excludes `@example/quality`. A test prefix is not enough to assign Quality.
- **CO-co01-h15:** `100010` confirms `@example/core`. This is a Payments source-model signature, not a rule for all Payments or model files.
- **CO-co01-h12:** `110001` confirms `@example/payments` for the stated Python Payments test profile. It does not establish that the module alone determines ownership.
- **CO-co01-h20:** `011001` excludes `@example/sdk-tooling`. A `generated` directory is not an automatic tooling override.
- **CO-co01-h03:** `111100` excludes `@example/core`; it does not confirm any other owner. Use the exclusion as stated, not as independent support for a proposed condition or priority.

These records constrain policies only within their repository instance. A rejection does not reveal whether the rejected team’s condition failed, was preempted, or was the default that a match bypassed.

## Execution Checklist
1. **Extract the six facts.** Split the path on `/`. Treat the last component as the filename and all preceding components as directories.
   - `a`: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - `b`: The path starts with `sdk/tests/`.
   - `c`, `d`, `e`: Some directory component is exactly `generated`, `v2`, or `models`, respectively. Check all directory depths.
   - `f`: The filename ends with `.py`.
   
   For example, `sdk/tests/payments/v2/generated/models/refund.test.ts` has signature `111110`: the first five facts are true, and the `.py` suffix test is false.
2. **Record usable feedback.** For each same-instance observation, use its path or fully specified signature, submitted label, and verdict. Correct feedback requires that label; incorrect feedback excludes only that label. Keep independent observations separate, and count repeated summaries of the same record only once. Do not fill in facts omitted from a description.
3. **Cover the legal policy space if no policy is supplied.** Distribute the six facts across three ordered groups of one to three facts, using each fact exactly once. The group sizes are `2,2,2` or a permutation of `1,2,3`. For each group, consider every permitted form: a single fact; all AND or all OR for two or three facts; and, for three facts, `X AND (Y OR Z)` or `X OR (Y AND Z)` with each possible choice of `X`. Assign the four distinct allowed labels to the three conditions and default in every possible ordering.
4. **Filter and verify.** For each candidate policy, classify every historical signature by first match or default. Discard a policy if it violates any confirmation or exclusion. Use the absent-fact bounds as sanity checks, not as substitutes for evaluating the conditions.
5. **Check agreement on the target.** Recheck the target signature and evaluate it under the supplied policy or every surviving candidate. If there is one supported result, use exactly that label: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`. If surviving policies disagree, the evidence does not identify a unique owner. If none survive, recheck path parsing, record provenance, feedback polarity, and candidate coverage. Neither case establishes a verified label.

## Cautions
Match whole directory components: `generated_models` is neither `generated` nor `models`. A later `payments` directory, a filename such as `refund.test.ts`, and the file’s business purpose do not change the module fact. Do not infer ownership from team names, retrieval scores, peer links, or a nearly matching path. Do not substitute ordinary CODEOWNERS precedence for the benchmark’s first-true rule. The supplied action space gives allowed label values, not repository inspection or feedback operations.

Current observations and environment feedback always override this skill.