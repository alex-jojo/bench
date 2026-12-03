---
name: gb01-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the current order slip and the instance's recorded evidence. Read all five attributes: `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`. Packing is irreversible, and live calls do not reveal step rewards.

## Procedure

1. **Look for an exact successful match.** If a historical episode has `task_success=true` and matches all five current attributes, use its sealed box as the exact packing list: one unit of each listed ID and zero of every absent ID. Do not reuse a list from a partial match or a failed attempt.
2. **If there is no exact successful match, pool the records.** Every successful sealed box labels all eight shelf IDs for its profile. In any episode, a reward of 1 on an item's first successful pack means it was required; a reward of 0 on that first pack means it was excluded. Ignore rejected calls and duplicate-pack rewards as item labels. An item never packed has no step label. A failed sealed box rules out its exact contents for that profile but does not identify a specific mistake. If it contained only distinct, confirmed required items, at least one omitted item was required. Tool-call success and rewards for every packed item do not prove the box was complete.
3. **Classify every shelf ID before packing.** For each item, test constant rules and all Boolean rules on one or two attributes against the labels from every profile. When applying failed-box constraints, discard combinations of item rules that would produce a known failed sealed box. For the current profile, mark an item required if all remaining possibilities include it, excluded if none do, and unresolved otherwise. Check all supplied records for evidence that resolves unknowns. If ambiguity remains, choose a complete list supported by a consistent set of rules, preferring simpler rules when the evidence does not distinguish them. Treat unresolved choices as estimates, not confirmed exclusions; do not infer requirements from item names.
4. **Pack, verify, and seal.** Pack each ID in the chosen list exactly once, in any order. Check the updated box and calls remaining after each pack, and reserve one call to seal. Call `seal({})` only after verifying that the open box contains exactly one of every item on the list and nothing else.