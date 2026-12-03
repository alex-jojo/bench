# Evidence-Guided Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required quantity of each shelf item under this store’s fixed policy. The intended result is a sealed box containing exactly one unit of every required item and nothing else.

## Possible Strategies
- Read all five attributes: `birthday` and `gift_wrap` are true for Yes; `member` means a store member; `first_order` means the customer’s first purchase at this store; `courier` is true for courier delivery and false for counter pickup.
- Use a successful historical box with the same five attributes as an exact manifest. Compare quantities by ID, not packing order, when two records share a profile.
- Otherwise, apply the policy supported by the pooled records. To reconstruct or audit it, test constant rules and every Boolean truth table over one or two attributes for each shelf ID. Discard rules that contradict reliable labels. An item’s current requirement is resolved if all surviving possibilities agree on the current profile, even if they disagree on other profiles.

## Retrieved Lessons
The historical records summarized in evidence-guided-gift-box-packing support this policy for the supplied shelf:

- `a` Tea and `b` Cookies: always required.
- `c` Birthday card: required exactly when `birthday` is true.
- `d` Tasting sample: required exactly when both `member` and `first_order` are true. A first order alone is not enough.
- `e` Decorative ribbon: required exactly when `gift_wrap` is true.
- `f` Extra cushioning pad: required exactly when `courier` is true.
- `x` Brand sticker and `y` Coaster: never required.

A successful sealed box labels every shelf ID, including those not present. In any historical episode, reward 1 on the first successful placement of an item means it was required; reward 0 on that first placement means it was unneeded. A duplicate, rejection, or submission does not label the item, and an item never placed has no step label. If a failed sealed box contains only distinct, known-required units, at least one absent item was required. Keep that as an “at least one” constraint rather than labeling each absent item.

## Execution Checklist
1. Verify the profile and shelf against the current observation. For the supplied all-true profile, the target is one each of `a b c d e f` and zero `x y`, based on the historical policy rather than the item names.
2. Compare the full live box with the target by counting units. For the observed empty box, six units are missing. With 12 calls remaining, the six placements and one submission fit the budget. Before any action, confirm the session permits it and that `calls_left` covers the missing units plus one submission. An extra or duplicate cannot be removed.
3. After each response, reconcile `ok`, `box`, `calls_left`, and `status` when reported. On rejection, read `error` and recheck the actual contents and remaining budget rather than assuming the expected change occurred. Only an open session permits another action.
4. The box is ready for submission only when every required quantity is one and every other quantity is zero. A successful submission with `status: sealed` confirms closure, not the hidden grade.

## Cautions
Do not infer requirements from item names, a failed outcome alone, or live acceptance. Live rewards are hidden, so placing an uncertain item is not a useful probe. Even full historical placement credit can coexist with an incorrect final box. If new evidence conflicts with the manifest, recheck the profile, quantities, and reward labels before committing any units.

Current observations and environment feedback always override this skill.