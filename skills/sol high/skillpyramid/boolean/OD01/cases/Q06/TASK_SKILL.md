# Infer a Checkout Promotion from Order Feedback

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one allowed promotion for a target order under a hidden, ordered store policy. The target label can be known even when the full policy is not.

## Possible Strategies
Convert the target and historical orders to the same six Boolean facts. A confirmed label for an identical profile from the same store instance settles the target unless the evidence conflicts. Otherwise, keep every legal policy that satisfies the available confirmations and rejections. Evaluate the target under each surviving policy and check whether they all predict the same label.

## Retrieved Lessons
`infer-ordered-promotion-rules` separates a condition being true from that condition winning: an earlier true condition can block a later one. A confirmed submission fixes the winning label for its exact profile. A rejection excludes only the submitted label; it does not identify a replacement or prove that a condition was false.

The detailed historical records supply these constraints when they belong to the current store instance. Facts not listed are false:

- `OD-od01-h13`: c, d, e → confirmed **CNY 20 off**.
- `OD-od01-h16`: a, f → confirmed **CNY 20 off**.
- `OD-od01-h01`: b, c, d, e, f → excluded **CNY 20 off**.
- `OD-od01-h14`: b, c, f → excluded **No promotion**.
- `OD-od01-h12`: c, d, f → confirmed **Free shipping**.

These are profile-specific constraints, not standalone rules. For example, the H12 confirmation does not establish that app use, the subtotal threshold, or weekend timing alone triggers Free shipping. A skill title, retrieval rank, or reference to a historical record is not feedback.

## Execution Checklist
1. **Normalize each order.** Set a for zero prior completed orders; b for “Member” (“Regular customer” is false); c for app ordering; d for merchandise subtotal of at least CNY 200 before discounts and excluding shipping; e for inclusion of a store-brand item; and f for Saturday or Sunday. Do not silently treat a missing field as false. As a check, the supplied target has only a, d, and e true.
2. **Record feedback by exact profile.** Require a confirmed label and exclude each rejected label for that profile. Do not transfer constraints to a similar profile or another store instance.
3. **Consider all legal policies.** Partition the six facts into three ordered, nonempty groups, each of size one to three, with each fact used exactly once. The size patterns are 1–2–3 in any order and 2–2–2. A singleton tests its fact; each larger group uses either all AND or all OR. Assign the four distinct labels to the three branches and the default, one each.
4. **Filter and predict.** For each policy, use the label of the first true condition, or the default if none is true. Discard any policy that misses a confirmed label or predicts a rejected label on its historical profile. Collect the distinct labels that the surviving policies predict for the target.
5. **Check the result before choosing.** One predicted label from a nonempty set of policies is decisive. Multiple predicted labels mean the evidence is inconclusive. If the task still requires one choice, choose among the supported labels and treat it as uncertain. If no policy survives, recheck fact extraction, instance provenance, and feedback polarity; an empty set is not agreement. The only allowed output values are **Double points**, **CNY 20 off**, **Free shipping**, and **No promotion**.

## Cautions
On an all-true profile, the first branch wins; on an all-false profile, the default wins. Each failed condition needs a false fact, and conditions share no facts. One false fact limits the winner to the first two branches, and two false facts rule out the default. With exactly three false facts, the default is possible only if each condition fails using one of them. This does not require three two-fact ANDs: a false singleton, a two-fact AND, and a three-fact AND can also all fail.

Do not assume **No promotion** is the default, treat policy counts as probabilities without a justified prior, or infer a submission command from an action space that only lists label values.

Current observations and environment feedback always override this skill.