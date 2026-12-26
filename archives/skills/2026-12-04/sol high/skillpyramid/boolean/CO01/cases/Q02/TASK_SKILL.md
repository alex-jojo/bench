# Infer Ordered Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the owner of a single changed file under a policy with three ordered conditions and a default. Use the supplied policy directly when available; otherwise infer only what the evidence supports.

## Possible Strategies
- With a supplied policy, evaluate the conditions in order. The first true condition wins; use the default only when all three are false.
- With a hidden policy, retain every rule list consistent with the public constraints and the usable historical feedback. The target can have a unique owner even when the full policy is not uniquely determined.

## Retrieved Lessons
The infer-ordered-path-ownership skill treats feedback as evidence about exact Boolean profiles. A confirmation fixes the winner for that profile; a rejection excludes only the submitted label. Neither tells you which other conditions matched but lost to an earlier one.

CO-co01-h15 reports a Core confirmation for a non-Python Payments source file with `models` but neither `generated` nor `v2`. CO-co01-h12 reports a Payments confirmation for a Python Payments test with none of those three directories. These are profile-specific confirmations, not general Payments or Core rules. CO-co01-h13 and CO-co01-h20 report different exclusions for generated tests that differ in their `models` and Python facts; neither exclusion transfers to a source file. CO-co01-h01 likewise excludes Core only for its stated profile. Use such records as constraints only when their full profile, feedback, and current-instance provenance are established.

## Execution Checklist
1. **Extract the six facts.** Split the path on `/` and set aside the last component as the filename.
   - **a:** The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - **b:** The path starts with `sdk/tests/`.
   - **c, d, e:** A directory component at any depth is exactly `generated`, `v2`, or `models`, respectively.
   - **f:** The filename ends with `.py`.

   For example, `sdk/src/orders/v1/generated/models/dispatch.py` makes only **c**, **e**, and **f** true. That profile alone does not identify the owner.

2. **Prepare the evidence.** Extract the same six facts for each usable historical observation. For correct feedback, require the submitted label to win. For incorrect feedback, require the winner to differ from the submitted label. A confirmed all-false profile fixes the default because no permitted condition can match it.

3. **Check or reconstruct the policy.** Verify that the three conditions use all six facts exactly once, with no negation. If the policy is hidden, consider every ordered partition of the facts into three groups of one to three facts. For each group, consider the permitted expressions: a single fact, an all-AND or all-OR expression, or, for three facts, `X AND (Y OR Z)` or `X OR (Y AND Z)` with each possible choice of `X`. Assign the four allowed labels bijectively to the three positions and the default. Evaluate each candidate against every usable observation using first-match semantics and discard any candidate that violates the feedback.

4. **Check the target prediction.** With a supplied policy, use its winning label. With an inferred policy, use a label only if at least one candidate survives and every survivor returns that label for the target. The allowed values are `@example/payments`, `@example/quality`, `@example/sdk-tooling`, and `@example/core`. If survivors disagree, the evidence is insufficient; if none survive, recheck path parsing, provenance, feedback polarity, and rule structure.

## Cautions
Do not infer ownership from business purpose, label names, or similar-looking paths. A later `payments` directory does not establish the module, and a filename or compound component such as `generated_models` does not satisfy a directory fact. Never let a later match override an earlier one.

As a consistency check, each false condition needs at least one false fact of its own. With only two false facts, the default is unreachable; with only one, the winner must be in the first two positions.

Current observations and environment feedback always override this skill.