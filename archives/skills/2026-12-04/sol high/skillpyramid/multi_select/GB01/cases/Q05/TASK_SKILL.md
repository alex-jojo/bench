# Evidence-Guided Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required quantity for each shelf ID. The goal is a sealed box with exactly one unit of every required item and no other units.

## Possible Strategies
Read the flags in this order: birthday, member, first_order, gift_wrap, courier. Birthday and gift wrapping follow the slip’s Yes/No answers; membership and first-purchase status follow the customer record; counter pickup means courier is false.

Prefer a successful sealed box that matches all five flags. If there is no exact match, evaluate each item against the applicable reference policy or infer its rule from the historical records. Consider constant rules and every Boolean truth table on one or two flags. An item is resolved when all rules that fit its evidence give the same answer for the current profile, even if they disagree on other profiles.

## Retrieved Lessons
The records summarized in evidence-guided-gift-box-packing support this policy for the reference store:

- `a` Tea and `b` Cookies are always required.
- `c` Birthday card requires birthday.
- `d` Tasting sample requires both member and first_order.
- `e` Decorative ribbon requires gift_wrap.
- `f` Extra cushioning pad requires courier.
- `x` Brand sticker and `y` Coaster are never required.

If these records apply to the current store and no newer evidence conflicts, the all-false profile calls for one `a` and one `b`. That is a prediction from the policy, not a directly observed successful match.

## Execution Checklist
1. Confirm the current flags, shelf IDs, box quantities, remaining calls, and session status.
2. Group historical attempts by exact profile; compare final quantities without merging episodes. A successful sealed box gives complete labels. In any episode, a reward of 1 on the first successful placement of an ID means it was required; a reward of 0 on that first successful placement means it was not. Ignore duplicate placements, rejected calls, and sealing when extracting item labels. An item never placed has no step label.
3. Record the target as one unit per required ID and zero per unneeded ID. Treat disagreement among surviving rules as unresolved and recheck the evidence before any irreversible change.
4. Check that the session is open, the current box has no extras or duplicates, and remaining calls cover every missing unit plus one for submission. The current action space supplies no executable operations, so these are readiness checks only.
5. Before submission, verify exact quantities, not just the set of IDs. After an authorized submission, an accepted result with sealed status confirms submission, not the hidden grade.

## Cautions
A failed box can contain rewarded placements. If a failed sealed box contains only known required items with no duplicates, at least one required item was omitted, but the failure does not identify which one. Shelf names are not policy evidence. Never use live placement to test a guess: rewards are hidden, placements cannot be reversed, and rejected calls still consume budget.

Current observations and environment feedback always override this skill.