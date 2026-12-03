# Infer Exact Gift-Box Contents

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items the current order requires. The goal is a sealed box with exactly one unit of each required item and zero units of every other item.

## Possible Strategies
Read all five order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`. Birthday and gift wrapping are true when marked Yes; membership means current store membership; first order means the customer's first purchase at this store; courier is false for counter pickup. Match historical records on the full five-attribute profile, not just the attribute mentioned in the task.

Use a successful sealed box for an exact profile match. Otherwise, apply the established policy if the records are for the same store and shelf. To reconstruct or check the policy, test each item separately against constant rules and every Boolean truth table on one or two attributes. An item's requirement is resolved for the current order if all surviving rules agree on that profile, even if they differ elsewhere. Keep disagreements unresolved; if no rule survives, recheck the profile and evidence labels.

## Retrieved Lessons
The pooled R01–R20 records in `evidence-guided-gift-box-packing` support this store policy:

- `a` (Tea) and `b` (Cookies): always required.
- `c` (Birthday card): required when `birthday` is true.
- `d` (Tasting sample): required only when both `member` and `first_order` are true.
- `e` (Decorative ribbon): required when `gift_wrap` is true.
- `f` (Extra cushioning pad): required when `courier` is true.
- `x` (Brand sticker) and `y` (Coaster): never required.

For the supplied order, only `first_order` is true, so the target is one `a` and one `b`. First-order status alone does not qualify the customer for a tasting sample.

A successful sealed box labels every shelf ID, including absent items. In any recorded attempt, the reward on an item's first successful addition labels that item: 1 means required, 0 means unneeded. Zero on a duplicate, a rejected call, or submission does not label an item; an untried item has no step label. Compare final quantities by ID across identical profiles when one record is successful. If a sealed box failed but contains only confirmed required items and no duplicates, at least one omitted item was required; the failure does not identify which one.

## Execution Checklist
1. Resolve the current profile and write down the target quantity for every shelf ID before making irreversible changes.
2. Compare the target with the full live box, counting duplicates. Check that the session permits changes and that remaining calls cover every missing unit plus one for submission.
3. Add only missing required units. After each attempt, reconcile `ok`, any `error`, the actual box quantities, `calls_left`, and `status` before proceeding. Rejected calls still consume budget.
4. Submit only when the box matches every target quantity and the session permits submission. Verify that submission was accepted and the box is sealed; this does not reveal the hidden grade.

## Cautions
Do not infer requirements from item names or use live additions as probes. Items cannot be removed, and acceptance confirms placement, not necessity. A failed historical outcome alone does not identify a mistake, and rewarded additions do not prove the final box was correct. The supplied action space is empty, so this checklist states decision criteria without prescribing command syntax.

Current observations and environment feedback always override this skill.