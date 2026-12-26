# Infer Exact Gift Box Contents

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf IDs the store requires for the current order. The goal is a sealed box containing exactly one unit of each required item and no other units.

## Possible Strategies
Use a successful historical box as an exact recipe only when all five order attributes match. Otherwise, apply the policy supported by the pooled records for this store. If that policy needs to be reconstructed, test constants and all Boolean truth tables on one or two attributes for each item separately. Discard rules that contradict reliable labels. An item is decided for the current order when all surviving rules agree on its inclusion, even if they disagree on other profiles.

## Retrieved Lessons
The pooled records summarized in evidence-guided-gift-box-packing support this policy for the supplied shelf:

- `a` (Tea) and `b` (Cookies): always required.
- `c` (Birthday card): required exactly when `birthday` is true.
- `d` (Tasting sample): required exactly when both `member` and `first_order` are true.
- `e` (Decorative ribbon): required exactly when `gift_wrap` is true.
- `f` (Extra cushioning pad): required exactly when `courier` is true.
- `x` (Brand sticker) and `y` (Coaster): never required.

A successful sealed box labels every shelf ID: one unit means required and zero means not required. Compare final quantities, not just ID sets, when evaluating attempts with the same profile against a successful box.

In any historical attempt, the first successful addition of an item earns 1 if required and 0 if unneeded. A zero on a duplicate, rejected action, or seal does not label the item. An unpacked item in a failed attempt has no step label. If a failed sealed box contains only known required items, each once, at least one omitted item was required; the failure does not identify which one.

## Execution Checklist
1. Read all five facts: birthday occasion and gift wrapping from the slip’s Yes/No fields, membership from store membership status, first order from purchase history, and delivery mode as courier versus counter pickup. Read the current shelf, box quantities, and remaining calls.
2. Determine the full target before adding anything. For the supplied first-order member with no birthday occasion, no gift wrapping, and counter pickup, the target is one each of `a`, `b`, and `d`. Recompute the target if the order facts differ.
3. Compare the observed box with the target by quantity. Before adding a missing unit, check that the session permits another action and that the remaining calls cover all missing units plus one for sealing. The 12-call limit includes rejections.
4. Add only missing required units, once per ID. After each attempt, reconcile the result, full box quantities, session status, and remaining budget. If an attempt is rejected, read the error and check the updated state before deciding whether to retry.
5. Seal only after verifying that the open box matches the target exactly. Confirm that submission succeeded and the resulting status is sealed; this does not reveal the hidden grade.

## Cautions
Additions are irreversible, so never add an uncertain item as a probe. Live acceptance confirms placement, not necessity, and live rewards are hidden. Treat unresolved items as undecided, not excluded. If reliable evidence conflicts, recheck the profile, quantities, and reward labels before committing. Do not infer requirements from product names or from a failed outcome alone.

Current observations and environment feedback always override this skill.