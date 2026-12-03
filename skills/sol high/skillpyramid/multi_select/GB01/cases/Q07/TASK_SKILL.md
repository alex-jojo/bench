# Evidence-Guided Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items the store requires for the current order. The target is a sealed box with one unit of each required item and no extras or duplicates.

## Possible Strategies
Match all five order attributes before treating a successful historical box as an exact recipe. If no exact match exists, apply the policy supported by the pooled records. To reconstruct or recheck that policy, test constants and all Boolean truth tables on one or two attributes separately for each shelf ID. Reject rules that contradict a reliable label. A current decision is resolved when all surviving rules agree on the current profile, even if they disagree on other profiles.

## Retrieved Lessons
The R01–R20 records summarized in `evidence-guided-gift-box-packing` support this store policy:

- `a` (Tea) and `b` (Cookies): always required.
- `c` (Birthday card): required when `birthday` is true.
- `d` (Tasting sample): required only when both `member` and `first_order` are true.
- `e` (Decorative ribbon): required when `gift_wrap` is true.
- `f` (Extra cushioning pad): required when `courier` is true.
- `x` (Brand sticker) and `y` (Coaster): never required.

A successful sealed box labels every shelf ID, including those absent. Compare quantities by ID, not just membership, when attempts share the same profile. In any historical episode, a verified first successful placement labels that item: reward 1 means required; reward 0 means unneeded. A duplicate, rejected call, or sealing step gives no item label. If a failed sealed box contains only distinct items already verified as required, at least one absent item was required; the failure alone does not identify which one.

## Execution Checklist
1. Read all five attributes from the current observation. Use the slip’s Yes/No values for `birthday` and `gift_wrap`, store membership for `member`, first purchase for `first_order`, and courier delivery rather than counter pickup for `courier`.
2. Classify every current shelf ID as required, excluded, or unresolved. Set target quantities to one for required items and zero for excluded items. Do not treat an unresolved item as excluded by default.
3. Compare the full live box with the target quantities. Before any addition, verify that the session is open, that there are no surplus units, and that the remaining calls cover all missing units plus one for submission. The episode starts with 12 calls; rejected calls also consume budget.
4. After each available action, check `ok`, `box`, `status`, and `calls_left`. On rejection, read `error` and reconcile the current box and budget before considering another action.
5. The box is ready for submission only when every quantity matches. After submission, `ok: true` and `status: sealed` confirm submission, not the hidden grade. The supplied action space is empty, so use these checks without assuming any executable command is available.

## Cautions
Item names are not evidence of the packing policy. Successful placement confirms a state change, not that the item was needed. Live rewards are hidden and additions are irreversible, so never add uncertain items as probes. If evidence conflicts, recheck the profile, quantities, and reward labels before changing the box.

Current observations and environment feedback always override this skill.