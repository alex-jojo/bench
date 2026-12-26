# Infer Ordered Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one allowed owner for a changed file when every policy consistent with the benchmark rules and same-instance feedback predicts that owner.

## Possible Strategies
Represent the target and each historical path by the same six Boolean facts. Treat confirmations as required predictions and rejections as forbidden predictions for their exact signatures. Enumerate the valid ordered policies, discard those that conflict with the evidence, and compare the survivors’ predictions for the target. Different policies can agree on the target without revealing the full ownership policy.

## Retrieved Lessons
The `infer-ordered-path-ownership` skill shows why an all-false confirmation fixes the default: every permitted condition uses only positive facts. It also gives a useful check: because the conditions use disjoint facts, each false condition needs a different absent fact. With fewer than three absent facts, the default cannot win.

The following retrieved observations are evidence for the supplied instance only. Each signature lists all true facts; omitted facts are false.

- Confirmed: H12 (`a,b,f`) → `@example/payments`; H05 (`b,e,f`), H15 (`a,e`), and H16 (no true facts) → `@example/core`; H08 (`b,c,d,e,f`) → `@example/quality`.
- Rejected: H13 (`b,c,e`) excludes `@example/quality`; H20 (`b,c,f`) and H11 (`d,e`) exclude `@example/sdk-tooling`; H19 (`b`) excludes `@example/payments`.

These are constraints on policy predictions, not standalone rules. For example, H13 shows why the test prefix alone does not establish Quality ownership, and H20 shows why an exact `generated` directory does not automatically make Tooling the winner.

## Execution Checklist
1. **Extract the facts.** Split the path on `/` and separate the final component as the filename. Set `a` if the module directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Set `b` if the path starts with `sdk/tests/`. Set `c`, `d`, and `e` if any directory component is exactly `generated`, `v2`, or `models`, respectively. Set `f` if the filename ends with `.py`.
2. **Check the evidence.** Use only same-instance observations. A confirmation requires equality with the submitted label; a rejection requires inequality and establishes no replacement. Do not treat a fact omitted from a partial description as false.
3. **Generate the candidate policies.** Partition the six facts into three ordered, nonempty groups of one to three facts, using each fact exactly once. For a singleton, use the fact itself. For two facts, consider AND and OR. For three, consider all-AND, all-OR, and both mixed forms, `X AND (Y OR Z)` and `X OR (Y AND Z)`, with each fact in turn as `X`. Assign the four distinct allowed labels to the three conditions and the default in every possible arrangement, fixing the default if confirmed by an all-false observation.
4. **Filter using first-match precedence.** For each historical signature, evaluate the conditions in order. The first true condition determines the prediction; use the default only when all three are false. Keep only policies that satisfy every confirmation and exclusion.
5. **Check agreement.** If at least one policy survives and every survivor predicts the same owner, use that exact allowed label. If survivors disagree, the evidence does not determine an owner. If none survive, recheck path parsing, rule forms, precedence, and feedback attribution before choosing a label.

As a worked check, `sdk/tests/orders/v2/custom/models/test_dispatch.py` has signature `b,d,e,f`. With the exact same-instance observations above, the surviving policies agree on `@example/quality`; the target path alone does not establish that owner.

## Cautions
Do not infer ownership from team names, file purpose, or similarity to a historical path. A later `payments` directory does not set `a`, and a component such as `generated_models` sets neither `c` nor `e`. A matching condition can lose to an earlier one, so do not infer precedence or a formula from one confirmation. Do not carry historical labels or a confirmed default into another instance.

Current observations and environment feedback always override this skill.