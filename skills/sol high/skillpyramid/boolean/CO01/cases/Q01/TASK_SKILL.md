# Infer Ordered Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the owner of one changed file under a three-condition, first-match ownership policy. When the policy is hidden, choose a label only if every policy consistent with the verified feedback assigns that label to the target.

## Possible Strategies
Convert the target and each historical path into the same six Boolean facts. Treat historical feedback as constraints on the winning owner for each exact fact pattern. Consider every ordered policy allowed by the benchmark, discard those that contradict verified feedback, and compare the remaining policies on the target.

Use extreme patterns to simplify the check. With all facts false, every condition is false, so a confirmed owner identifies the default. With all facts true, every condition is true, so the first condition wins regardless of its form. The target `sdk/tests/payments/v2/generated/models/test_refund.py` has all six facts true; the remaining question is which label occupies the first position.

## Retrieved Lessons
`infer-ordered-path-ownership` supplies the agreement test: the policy itself need not be unique if all compatible policies give the target the same owner. A rejected label constrains the outcome, not whether that label’s condition matched. Its condition could have been false or preempted by an earlier match.

The historical examples illustrate why exact patterns matter. `CO-co01-h15` confirms Core for a non-Python Payments source file under `models` with neither `generated` nor `v2`. `CO-co01-h13` excludes Quality for a non-Python, non-Payments test under `generated` and `models` without `v2`. `CO-co01-h20` excludes SDK Tooling for a generated Python test outside Payments with neither `v2` nor `models`. The Payments confirmation in `CO-co01-h12` and the Core confirmation in `CO-co01-h05` likewise apply only to their stated profiles. Use these summaries as evidence only where the exact pattern, feedback, and current-instance provenance are established; none establishes a general ownership rule.

## Execution Checklist
1. Split each path on `/`. Treat the last component as the filename and check the facts in order:
   - `a`: The path starts with `sdk/src/` or `sdk/tests/`, and the directory immediately after that prefix is exactly `payments`.
   - `b`: The path starts with `sdk/tests/`.
   - `c`, `d`, `e`: A directory component at any depth is exactly `generated`, `v2`, or `models`, respectively.
   - `f`: The filename ends with `.py`.
2. For each usable historical observation, record its six facts, submitted label, and feedback. Correct feedback requires that label to win; incorrect feedback excludes only that label. Do not fill in facts omitted by a summary or treat an unmentioned label as confirmed.
3. Partition the six facts into three ordered groups of one to three facts, with each fact used exactly once. A one-fact group uses that positive fact. A two-fact group uses AND or OR. A three-fact group uses all AND, all OR, `X AND (Y OR Z)`, or `X OR (Y AND Z)`; for mixed forms, consider each fact as `X`. Assign the four allowed labels bijectively to the three conditions and the default.
4. For each candidate, evaluate every observation in order: use the label of the first true condition, or the default if none is true. Retain the candidate only if it honors every confirmation and exclusion.
5. Evaluate the target under every surviving candidate. If at least one survives and all assign the same owner, use that exact label: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`. If no candidates survive, recheck path parsing, feedback, and enumeration. If different labels remain possible, the evidence is insufficient; do not treat the most frequent candidate label as proof.

## Cautions
Check whole directory components, not substrings, and never include the filename in directory checks. A later `payments` directory, a refund-related filename, and the apparent business purpose do not establish the Payments module. Keep `generated` and `models` separate even when nested. Do not infer priority from a label’s name or from a nearby confirmed example.

As a sanity check, each false condition needs an absent fact from its own group. With only one absent fact, the winner must be first or second; with only two absent facts, the default is unreachable. These checks constrain the winning position, not its label.

Current observations and environment feedback always override this skill.