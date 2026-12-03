# Infer Ordered Path Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the owner of a single changed file from the allowed labels. If the policy is not supplied, determine whether the evidence uniquely identifies the target’s owner, even if it does not uniquely identify the policy.

## Possible Strategies
Apply the current policy directly if it is known. Otherwise, enumerate the permitted ordered policies, discard those that contradict current-instance evidence, and compare the remaining predictions for the target. Evaluate every policy by its first true condition, using the default only if none is true.

## Retrieved Lessons
The retrieved `infer-ordered-path-ownership` skill distinguishes agreement on a target owner from agreement on the whole policy. It also identifies the all-false signature as a direct test of the default: every permitted condition is false on that signature.

`CO-co01-h12`, `CO-co01-h05`, and `CO-co01-h15` supply confirmed owners for specific signatures, not general rules for payments, tests, or models. `CO-co01-h13` and `CO-co01-h20` supply exclusions, not replacement owners. A team’s condition might fail or be preempted; a confirmation likewise does not tell you which other conditions matched.

## Execution Checklist
1. **Derive the signature.** Split the path on `/` and separate the final component as the filename. Record facts in `abcdef` order:
   - `a`: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
   - `b`: The path starts with `sdk/tests/`.
   - `c`, `d`, `e`: A directory component at any depth is exactly `generated`, `v2`, or `models`, respectively.
   - `f`: The filename ends with `.py`.
2. **Record evidence for the current instance.** A correct submission requires its label on that observation; an incorrect submission excludes only its label. If a reliable summary leaves fields unspecified, keep those bits unknown. For that observation, a candidate must satisfy the feedback on at least one completion of the unknown bits. Do not treat a partially described observation as feedback on every completion.
3. **Cover the permitted rule space.** Partition the six facts into three ordered, nonempty groups of at most three facts, using each fact once. For a one-fact group, use the fact itself. For two facts, include AND and OR. For three, include all-AND, all-OR, and both mixed forms `X AND (Y OR Z)` and `X OR (Y AND Z)`, trying each fact as `X`. Assign the four distinct labels to the three rule positions and the default. If the all-false owner is confirmed, fix the default to that label.
4. **Filter and verify.** For every candidate, evaluate each observation in rule order. Keep only candidates that respect every confirmation and exclusion. As a cross-check, a signature with fewer than three false facts cannot reach the default: each failed condition requires a different false fact because the groups are disjoint.
5. **Check target agreement.** If at least one candidate survives and all predict the same label, use that label. Multiple predictions mean insufficient evidence; zero surviving policies mean the evidence or interpretation should be rechecked. The only allowed label values are `@example/payments`, `@example/quality`, `@example/sdk-tooling`, and `@example/core`; there is no abstention label.

For the supplied instance, a sufficient evidence set is:
- Confirmed: `000000` → Core (H16), `010011` → Core (H05), `110001` → Payments (H12), `100010` → Core (H15), and `011111` → Quality (H08).
- Excluded: `011010` cannot be Quality (H13), and `011001` and `000110` cannot be SDK Tooling (H20 and H11, respectively).
- Partially described confirmation: H07 is a Python test in the payments module with a `v2` directory. Its signature is `11?1?1`; at least one completion must yield Payments.

With these constraints, the supplied target `sdk/tests/payments/v1/generated/models/test_refund.py` has signature `111011`, and every surviving policy yields `@example/payments`. This is a check for this instance, not a rule to carry to another repository policy.

## Cautions
Do not use substrings, a later `payments` directory, the file’s business purpose, or a directory name in the filename as evidence. Do not infer priority from apparent specificity or map fact names directly to team names. Use only historical outcomes supported by the supplied content and belonging to the current instance; titles and retrieval scores are not feedback.

Current observations and environment feedback always override this skill.