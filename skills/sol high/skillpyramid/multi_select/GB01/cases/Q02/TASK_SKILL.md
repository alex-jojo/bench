# Evidence-Guided Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the store’s fixed per-item policy to the current order. The sealed box must contain exactly one unit of each required shelf item and zero units of every other item.

## Possible Strategies
Match all five order attributes before treating a successful historical box as an exact recipe. If there is no exact match, use the policy supported by the pooled records. Reconstruct or revalidate the policy if new evidence conflicts with it.

The supplied summary of records R01–R20 supports this policy for the listed shelf:
- `a` Tea and `b` Cookies: always required.
- `c` Birthday card: required when `birthday` is true.
- `d` Tasting sample: required only when both `member` and `first_order` are true.
- `e` Decorative ribbon: required when `gift_wrap` is true.
- `f` Extra cushioning pad: required when `courier` is true.
- `x` Brand sticker and `y` Coaster: never required.

## Retrieved Lessons
- A successful sealed box gives exact counts for every shelf ID. For identical profiles, compare a failed box against a successful one by quantity: deficits are missing units and surpluses are extras.
- In historical records, the first successful addition of an item labels it required at reward 1 or unneeded at reward 0. A zero on a duplicate, rejected call, or submission does not label the item. An item absent from a failed attempt has no step label.
- A failed sealed box rules out that exact set of quantities. If all packed units are known to be required and none are duplicated, at least one omitted item was required; do not assume which one.
- To reconstruct the policy, test constants and all Boolean truth tables on one or two attributes for each ID. Reject rules that contradict item labels, then use failed final boxes to rule out incompatible combinations of rules. An item is resolved for the current profile if all surviving possibilities agree on it, even if its full rule is not unique.

## Execution Checklist
1. Read `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` from the current order. Birthday and gift wrapping are true for Yes; membership and first purchase are separate facts; counter pickup means `courier` is false.
2. Compute the target counts before changing the box. For the supplied birthday, nonmember, first-order, unwrapped pickup profile, the supported target is one each of `a`, `b`, and `c`, and zero of every other ID.
3. Check that the session is open and that the remaining budget covers each missing unit plus one call for submission. Count units in the full box rather than checking only which IDs appear.
4. Where the live action space permits, add only missing required units. After each response, check `ok`, the full box, `calls_left`, and `status`. On rejection, read `error` and reconcile the observed box and budget before proceeding.
5. Submit only when the open box exactly matches the target counts. Confirm that the response indicates success and `status` is `sealed`; this confirms submission, not the hidden grade.

## Cautions
Every addition is irreversible, and rejected calls count against the 12-call limit. Do not add an uncertain item as a probe: live rewards are hidden, and a successful addition confirms placement, not necessity. If evidence disagrees or the box already contains a surplus, reconcile the latest observations before proceeding; additional units cannot repair an extra.

Current observations and environment feedback always override this skill.