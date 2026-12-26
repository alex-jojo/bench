# Infer Gift Box Contents

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items the current order requires. The goal is a sealed box containing exactly one unit of each required item and no extras.

## Possible Strategies
Read all five order attributes: `birthday` and `gift_wrap` are true for Yes on the slip; `member` means store membership; `first_order` means the customer's first purchase at this store; `courier` means courier delivery rather than counter pickup.

A successful historical box with the same values for all five attributes gives the exact target quantities. Otherwise, apply the evidence-backed store policy. If the policy needs to be reconstructed, consider both constants and every Boolean truth table on one or two attributes for each item separately. Discard rules that contradict reliable labels. If all surviving rules agree on the current profile, use that decision even if the full rule remains unknown. If they disagree, the item is unresolved.

## Retrieved Lessons
The pooled records summarized in `evidence-guided-gift-box-packing` support this policy for the supplied shelf:

- `a` Tea and `b` Cookies: always required.
- `c` Birthday card: required when `birthday` is true.
- `d` Tasting sample: required only when both `member` and `first_order` are true.
- `e` Decorative ribbon: required when `gift_wrap` is true.
- `f` Extra cushioning pad: required when `courier` is true.
- `x` Brand sticker and `y` Coaster: never required.

A successful sealed box labels every shelf ID, including absent items. For a historical item’s first successful placement, reward 1 means required and reward 0 means unneeded. An item never placed in a failed attempt has no step label. Compare final **quantities**, not just item presence, when two attempts share a profile. If a failed sealed box contains only required items and no duplicates, at least one omitted item was required; do not treat that as a label for every omitted item.

## Execution Checklist
1. Read the current order and confirm the shelf IDs. For the supplied birthday-only profile, the supported target is one each of `a`, `b`, and `c`, with zero of every other ID.
2. Compare the full live box with the target by quantity. Identify missing units, extras, and duplicates. The box is irreversible, so verify the target before committing any unit.
3. Check the live call budget: allow one call per missing unit and reserve one for sealing. The episode starts with 12 calls; rejected calls also count.
4. After each placement, check `ok`, the full updated `box`, `calls_left`, and `status`. On rejection, read `error` and reconcile the actual box and budget rather than assuming a unit was added. Only an open episode permits another action.
5. Submit only when the box quantities exactly match the target. Verify that submission was accepted and the resulting status is `sealed`; this confirms submission, not the hidden grade.

## Cautions
Do not infer requirements from item names, a failed grade alone, or zero reward on a duplicate, rejection, or seal. Live rewards are hidden, and an accepted placement does not prove an item was required. Never add an uncertain item as a test. If evidence conflicts, recheck the profile, shelf mapping, quantities, and reward labels before committing.

Current observations and environment feedback always override this skill.