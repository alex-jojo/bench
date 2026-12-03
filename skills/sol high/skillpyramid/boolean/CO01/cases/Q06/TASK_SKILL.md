# Infer Ordered Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify one changed file by finding the owner that every policy consistent with the current instance’s evidence would select. The allowed owners are `@example/payments`, `@example/quality`, `@example/sdk-tooling`, and `@example/core`.

## Possible Strategies
Convert the target and historical paths into six Boolean facts. Use confirmations and exclusions to eliminate incompatible policies, then compare the remaining policies’ predictions for the target. Use logical shortcuts when they prove agreement without guessing the exact conditions or their order.

## Retrieved Lessons
- `infer-ordered-path-ownership` establishes the consensus test: the policy need not be uniquely identified if every compatible policy selects the same owner.
- `CO-co01-h12` confirms Payments for Python files under `sdk/tests/payments/` with no `generated`, `v2`, or `models` directory. That confirmation is for the exact fact pattern, not all payments files. Likewise, `CO-co01-h15` confirms Core for its non-Python payments source file under `models`, not for all model files.
- `CO-co01-h19` excludes Payments for the tests-only pattern. `CO-co01-h20` excludes SDK Tooling for a generated Python test outside payments with neither `v2` nor `models`. Neither exclusion identifies the actual owner.
- `CO-co01-h16` confirms Core on an all-false path, which establishes Core as the default in this instance. Every allowed condition uses only positive facts, so turning true facts off cannot make a false condition true. The H10 summary confirms Core on a generated Python source path. Since that path has `f` true and Core is the default, no condition can match the subset with only `f` true. Thus the example target `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` falls back to Core in every compatible policy, provided at least one policy survives the evidence checks.

## Execution Checklist
1. Split each path on `/` and reserve the last component for the filename. Record the facts in `a, b, c, d, e, f` order:
   - `a`: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - `b`: The path starts with `sdk/tests/`.
   - `c`, `d`, `e`: At least one directory component is exactly `generated`, `v2`, or `models`, respectively. Check all directory depths.
   - `f`: The filename ends with `.py`.
2. For each historical observation from the current instance, require equality with the submitted label if feedback was correct, or inequality with that label if feedback was incorrect. If a summary omits a fact, do not assume it is false; use only what the summary supports.
3. Consider all ordered partitions of the six facts into three nonempty groups of one to three facts. Use each fact exactly once. For each group, consider the allowed forms: one positive fact; all AND or all OR for two or three facts; and, for three facts, `X AND (Y OR Z)` or `X OR (Y AND Z)` with each possible choice of `X`. Assign the four distinct labels to the three ordered conditions and the default.
4. For each candidate, predict each historical label from the **first** true condition, using the default only if all three conditions are false. Retain the candidates that satisfy all supported evidence. As a cross-check, each false condition needs a different absent fact because the conditions use disjoint facts. With only two absent facts, the default is unreachable; with only one absent fact, the first or second condition must win.
5. Verify that at least one compatible policy exists. If every surviving policy predicts the same label for the target, use that exact allowed label as the classification. If predictions differ, the owner is unresolved. If no policy survives, recheck path parsing, feedback polarity, rule syntax, and precedence before drawing a conclusion.

## Cautions
Do not infer the module from the filename, business purpose, or a later `payments` directory. Match whole directory components: `generated_models` is neither `generated` nor `models`. Do not infer ownership from label names, retrieval rank, path similarity, or rejected submissions. Confirming the default on a true-fact subset does not establish the default on a superset, and adding facts can cause an earlier condition to win.

Current observations and environment feedback always override this skill.