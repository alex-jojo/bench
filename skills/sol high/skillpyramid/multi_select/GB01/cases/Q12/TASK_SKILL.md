# Evidence-Guided Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf IDs the current order requires, then verify that the sealed box contains exactly one of each required ID and nothing else.

## Possible Strategies
Read all five order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`. Counter pickup means `courier` is false. An exact match to a successful historical order must agree on all five attributes; its final quantities give the target directly. Otherwise, apply the supported store policy or reconstruct it from the available evidence.

To reconstruct the policy, test constants and every Boolean truth table on one or two attributes separately for each item. Eliminate rules that contradict a known item label. An item's decision is resolved for the current order if all surviving rules agree on that profile, even if they disagree elsewhere. If no rule survives, recheck the profile and labels; if surviving rules disagree, seek more evidence before adding the item.

## Retrieved Lessons
The supplied `evidence-guided-gift-box-packing` reference summarizes records R01–R20 and supports this policy for the same store and shelf:

- `a` Tea and `b` Cookies: always required.
- `c` Birthday card: required when `birthday` is true.
- `d` Tasting sample: required only when both `member` and `first_order` are true.
- `e` Decorative ribbon: required when `gift_wrap` is true.
- `f` Extra cushioning pad: required when `courier` is true.
- `x` Brand sticker and `y` Coaster: never required.

A successful sealed box labels every item, including those absent. In a failed episode, the reward on an item's first accepted addition labels that item: 1 means required, and 0 means unneeded. An item never added has no step label. Compare quantities, not just membership, across matching profiles. If a failed sealed box is known to contain no extras or duplicates, at least one absent item was required; the failure alone does not say which.

## Execution Checklist
1. Confirm the current facts and shelf IDs. For the supplied order, only `gift_wrap` is true, so the reference policy calls for one each of `a`, `b`, and `e`, and zero of every other ID.
2. Count the live box contents by ID. From the supplied empty box, three additions and one submission require four of the 12 available calls. Before any addition, ensure enough calls remain for all missing units plus submission. Only an open session permits another action.
3. Add only missing required units using the available action space. After each action, reconcile `ok`, the full `box`, `calls_left`, and `status`. If rejected, read `error` and recheck the box and budget before proceeding.
4. Before submission, verify that each required ID occurs exactly once, every other ID occurs zero times, and the session is open with a call remaining. After submission, check `ok` and `status`: a successful call with `status: sealed` confirms submission, not the hidden grade.

## Cautions
Additions cannot be undone. Never add an uncertain item as a probe: live rewards are hidden, and acceptance confirms placement, not necessity. Historical zero rewards on duplicates, rejected calls, or submission do not label an item. Full process credit does not rule out extras or duplicates. If current evidence conflicts with the reference policy, recheck the attributes, labels, and quantities before any irreversible action.

Current observations and environment feedback always override this skill.