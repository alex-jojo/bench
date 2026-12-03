# Infer and Verify Gift Box Contents

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf IDs the store requires for the current order. The goal is a sealed box with exactly one unit of each required ID and no extras or duplicates.

## Possible Strategies
Read all five Boolean attributes in order: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`. Birthday and gift wrapping follow the Yes/No fields on the slip; membership and first order describe the customer's relationship with the store; courier delivery is true and counter pickup is false.

A successful historical box with the same five attributes gives exact target quantities. Otherwise, apply the policy supported by the pooled evidence for this store. To reconstruct or verify it, test constants and all Boolean truth tables on one or two attributes separately for each shelf ID. Reject rules that contradict reliable item labels. An item is resolved for the current order if all surviving rules agree on its inclusion, even if its exact rule remains uncertain.

## Retrieved Lessons
The pooled records summarized in evidence-guided-gift-box-packing support this policy:

- `a` Tea and `b` Cookies: always required.
- `c` Birthday card: required exactly when `birthday` is true.
- `d` Tasting sample: required exactly when both `member` and `first_order` are true.
- `e` Decorative ribbon: required exactly when `gift_wrap` is true.
- `f` Extra cushioning pad: required exactly when `courier` is true.
- `x` Brand sticker and `y` Coaster: never required.

A successful sealed box labels every shelf ID by quantity. In any historical attempt, the first successful placement of an ID labels it required at reward 1 and unneeded at reward 0. An untried item has no step label. For identical profiles, compare quantities against a successful box when available. A failed sealed box rules out its exact quantity pattern; if every packed unit was required and there were no duplicates, at least one omitted ID was required, but failure alone does not say which.

## Execution Checklist
1. Read the live order and shelf, then compute the target before changing the box. For the supplied snapshot, `birthday`, `member`, and `courier` are true, while `first_order` and `gift_wrap` are false. The target is one each of `a`, `b`, `c`, and `f`, and zero of every other ID.
2. Compare the whole box array with the target by quantity. Count only missing required units toward the remaining placements. The box must be open for further action, and the budget must cover those placements plus one submission. The supplied empty box needs four placements and one submission, within its 12-call budget.
3. After any state change, check `ok`, the full box, `status`, and `calls_left`. If rejected, use the error and updated observation to reconcile state and budget before deciding what remains. Do not assume an accepted placement was necessary.
4. Submit only when every quantity matches the target, the session is open, and a call remains. A sealed status confirms submission, not the hidden final grade. The supplied action space is empty, so these checks do not prescribe a command.

## Cautions
Placements are irreversible, repeated placements add duplicates, and rejected calls consume budget. Live rewards are hidden, so do not use placements to test uncertain items. Zero historical reward on a duplicate, rejection, or submission does not establish exclusion. Rewarded placements do not prove the final box was correct. If evidence conflicts, recheck profile matching, quantities, and first-placement labels before making an irreversible choice.

Current observations and environment feedback always override this skill.