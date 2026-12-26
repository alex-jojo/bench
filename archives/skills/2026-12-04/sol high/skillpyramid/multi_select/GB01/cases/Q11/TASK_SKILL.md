# Infer and Verify Gift Box Contents

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items the store requires for the current order. A correct result is a sealed box with exactly one unit of each required item and no extras or duplicates.

## Possible Strategies
Read all five attributes from the order observation: `birthday` and `gift_wrap` reflect the corresponding Yes/No fields; `member` indicates store membership; `first_order` indicates the customer's first purchase from this store; `courier` distinguishes courier delivery from counter pickup. Do not treat attributes omitted from a short order summary as false.

A successful historical box with all five attributes matching the current order gives an exact manifest. Otherwise, use the established policy below if it is consistent with the current evidence. If the policy needs to be reconstructed, test constants and all Boolean truth tables on one or two attributes separately for each shelf ID. Reject rules that contradict reliable labels. The full rule need not be unique: a current item decision is resolved if all remaining evidence-consistent rules agree on this profile.

## Retrieved Lessons
The pooled R01–R20 records in evidence-guided-gift-box-packing support this policy for the supplied shelf:

- `a` Tea and `b` Cookies: always required.
- `c` Birthday card: required when `birthday` is true.
- `d` Tasting sample: required only when both `member` and `first_order` are true.
- `e` Decorative ribbon: required when `gift_wrap` is true.
- `f` Extra cushioning pad: required when `courier` is true.
- `x` Brand sticker and `y` Coaster: never required.

A successful sealed box labels every shelf item: present items are required and absent items are excluded. When a successful and a failed box share all five attributes, compare quantities by ID; a deficit identifies a missing unit and a surplus identifies an extra. Within each historical episode, a reward of 1 on the first successful placement of an ID labels it required; a reward of 0 on that placement labels it unneeded. An unplaced item in a failed episode has no step label. If a sealed box failed and every placed unit was known to be required with no duplicates, at least one unplaced item was required—not necessarily all of them.

## Execution Checklist
1. Read the full current profile and shelf, then compute the target quantities before making any irreversible placement. For the supplied observation, `birthday` and `first_order` are false, while `member`, `gift_wrap`, and `courier` are true. The target is one each of `a`, `b`, `e`, and `f`; membership alone does not qualify for `d`.
2. Check that the live session is open. Count the units already in the box and confirm that the remaining budget covers all missing required units plus one call for submission. If an extra or duplicate is already present, the exact target cannot be reached by adding more.
3. With authorized actions available, add only missing required units, once per ID. After each placement, verify `ok`, the full box quantities, `status`, and `calls_left`. After a rejection, read `error` and reconcile the actual state and remaining budget before proceeding.
4. Compare the live box against the target by quantity, not merely by ID presence. Proceed to sealing only when the session is open, a call remains, and the quantities match exactly. A successful response with `status: sealed` confirms submission, not the hidden grade.

## Cautions
Do not infer policy from item names or copy a historical manifest from a partial profile match. A failed outcome alone identifies no specific error; an established extra does not rule out a missing item. Ignore zero rewards from duplicate placements, rejected calls, and sealing when labeling item requirements. Live rewards are hidden, every placement is irreversible, and even rejected calls consume the 12-call budget. Never add an uncertain item as a probe. If new evidence conflicts with the retrieved policy, recheck the profile, quantities, and reward labels before committing.

Current observations and environment feedback always override this skill.