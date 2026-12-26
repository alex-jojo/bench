# Infer the Store Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one allowed promotion label for the target order. Determine whether the label follows from the evidence without requiring the entire store policy to be identified.

## Possible Strategies
Encode each order as six Boolean facts, then filter valid ordered policies against verified feedback from the current instance. Evaluate the target under every surviving policy. Different policies can establish the same target label.

Use simple structural checks to narrow the search: an all-true profile takes the first branch, and an all-false profile takes the default. Each failed condition consumes at least one false fact that no other condition uses. With one false fact, the winner must be among the first two branches; with two false facts, the default is impossible.

## Retrieved Lessons
The `infer-ordered-promotion-rules` skill separates a condition being true from that condition winning. A later condition may be true and still lose to an earlier one. Confirmations and exclusions constrain the winning label, not every condition that matched.

The provisional profiles `OD-od01-h02`, `OD-od01-h13`, and `OD-od01-h16` illustrate why a confirmed label on one profile does not establish its trigger or priority. `OD-od01-h01` and `OD-od01-h14` illustrate why a rejection removes only the submitted label on that exact profile. Use these summaries as leads, not as verified current-instance feedback.

## Execution Checklist
1. **Normalize the target and verified historical orders.** Set `a` for zero prior completed orders; `b` for `Member` (not `Regular customer`); `c` for an app order; `d` for a merchandise subtotal of at least CNY 200 before discounts and excluding shipping; `e` for at least one store-brand item; and `f` for Saturday or Sunday. As an encoding check, the supplied target has `a`, `c`, `e`, and `f` true and `b` and `d` false.
2. **Record feedback by exact profile.** For each verified current-instance submission, require the submitted label if marked correct and exclude only that label if marked incorrect. Keep records tied to their own orders. If no verified history is available, do not substitute retrieval metadata or provisional summaries.
3. **Generate and filter valid policies.** Partition the six facts into three ordered, disjoint groups of one to three facts, using each fact exactly once. A singleton is its own condition; for a larger group, consider both all-AND and all-OR. Assign each of the four labels exactly once across the three branches and the default. For each historical profile, predict the first true branch's label, or the default if no condition is true. Discard any policy that violates a confirmation or exclusion.
4. **Check the target predictions.** If at least one policy survives and all survivors predict the same target label, that label is established. If several labels remain, check any additional verified feedback against the profiles on which the surviving policies disagree. If no policy survives, recheck the fact encoding, profile-to-feedback pairing, and candidate coverage before drawing a conclusion.
5. **Return one allowed value.** Use exactly one of `Double points`, `CNY 20 off`, `Free shipping`, or `No promotion`. If a single choice is mandatory and the evidence remains inconclusive after checking, treat it as a best-effort guess, not a verified result.

## Cautions
Do not carry a label from a near match: changing one fact can make an earlier branch win. Do not assume `No promotion` is the default. With no verified feedback, the labels can be permuted freely, so the public rule structure alone cannot establish a specific label.

Current observations and environment feedback always override this skill.