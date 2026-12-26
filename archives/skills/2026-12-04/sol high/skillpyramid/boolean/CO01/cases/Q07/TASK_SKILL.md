# Infer Ordered Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the owner of one changed file using the benchmark’s six path facts and first-match policy. A unique owner can be established even when the full policy cannot.

## Possible Strategies
If the current policy is explicit, evaluate its three conditions in order and use its default only if none is true. Otherwise, filter the policies allowed by the public rules against the current-instance feedback. Evaluate the target under every surviving policy. An owner is verified only if at least one policy survives and all survivors agree.

## Retrieved Lessons
- `infer-ordered-path-ownership`: Confirmations and exclusions constrain the owner selected by the entire ordered policy, not whether an individual condition is true. An all-false observation with confirmed feedback identifies the default, since every allowed condition uses only positive facts.
- `CO-co01-h15` and `CO-co01-h12`: Payments source models and Payments Python tests illustrate why evidence must be tied to the exact six-fact signature. Neither a shared module nor a familiar filename establishes the owner for a different signature.
- `CO-co01-h01`, `CO-co01-h13`, and `CO-co01-h05`: A rejection excludes only the submitted label on that signature. A confirmation does not establish which condition won or whether the default applied. Compare paths fact by fact, especially when source and test paths share nested directories.

## Execution Checklist
1. Split the target path and each usable historical path on `/`. The last component is the filename; only preceding components count as directories. Record the facts in this order:
   - **a:** The immediate module directory after `sdk/src/` or `sdk/tests/` is exactly `payments`. A later `payments` directory does not count.
   - **b:** The path starts with `sdk/tests/`.
   - **c, d, e:** A directory component at any depth is exactly `generated`, `v2`, or `models`, respectively.
   - **f:** The filename ends with `.py`.
2. For each independent historical record with a known signature and outcome, require equality to the submitted label if correct, or inequality to that label if incorrect. Apply all such constraints, including those from different paths with the same signature. Do not fill in missing facts or outcomes from retrieval titles, similarity scores, or peer links.
3. If inferring the policy, consider all ordered partitions of the six facts into three nonempty groups of at most three facts. For each group, use only the permitted positive forms: a singleton, all AND, all OR, or, for three facts, `X AND (Y OR Z)` or `X OR (Y AND Z)` with each possible choice of `X`. Assign the four distinct labels to the three conditions and the default in every possible arrangement. Keep a policy only if its first true condition, or its default when none matches, satisfies every historical constraint.
4. Compare the surviving predictions for the target. If none survive, recheck the path signatures, feedback, and permitted policy forms. If multiple labels remain possible, use further verified current-instance evidence only if supplied; otherwise the inference remains unresolved.
5. For a verified result, use exactly one declared label: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`. If the interface forces a choice despite ambiguity, do not treat that choice as a verified inference.

## Cautions
Do not substitute familiar CODEOWNERS conventions for the benchmark’s first-match rule. Exact directory components are not substring matches, and names such as `refund.py` do not imply Payments ownership. A later true condition cannot override an earlier true condition. As a consistency check, each false condition needs a different absent fact because the conditions use disjoint positive facts: with fewer than three absent facts, the default cannot apply. This can rule out a position without identifying the winning label.

Current observations and environment feedback always override this skill.