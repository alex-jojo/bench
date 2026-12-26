# Infer and Verify Gift Box Contents

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Apply the store’s fixed policy to the current order. The goal is a sealed box containing exactly one unit of every required shelf item and no extras or duplicates.

## Possible Strategies

- **Apply the established policy.** Read the five attributes in this order: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`. Birthday and gift wrap follow the slip’s Yes/No fields; membership and first purchase are separate facts; counter pickup means `courier` is false. For the same shelf and policy, the pooled R01–R20 evidence summarized in *evidence-guided-gift-box-packing* supports these rules:
  - `a` Tea and `b` Cookies: always required.
  - `c` Birthday card: required exactly when `birthday` is true.
  - `d` Tasting sample: required exactly when both `member` and `first_order` are true.
  - `e` Decorative ribbon: required exactly when `gift_wrap` is true.
  - `f` Extra cushioning pad: required exactly when `courier` is true.
  - `x` Brand sticker and `y` Coaster: never required.
- **Reconstruct the policy if evidence conflicts or the established rules do not apply.** For each ID, test constant rules and all Boolean truth tables over one or two attributes. Eliminate rules that contradict reliable item labels, and retain only combinations consistent with any omission constraints. Classify each item as required or not required if all surviving possibilities agree on the current profile. Otherwise mark it unresolved. There is no need to identify a unique rule if the current decision is already determined.

## Retrieved Lessons

- A successful sealed box labels every shelf ID: included IDs are required, and absent IDs are not. Match all five attributes before treating a historical box as an exact recipe. When comparing attempts with identical attributes, compare final quantities by ID; against a successful box, a deficit is a missing unit and a surplus is an extra.
- In a historical attempt, use the reward from the **first successful addition** of each ID: 1 means required, 0 means unneeded. A zero from a duplicate, rejected call, or submission does not label the item. An item never added has no step label.
- A failed sealed box does not identify the mistake by itself. If every packed unit was required and there were no duplicates, at least one absent item was required; keep that as an “at least one” constraint rather than labeling each absent item. If an extra or duplicate already explains the failure, there is no basis to conclude that anything was also missing.

## Execution Checklist

1. Read the current order, shelf IDs, box quantities, remaining calls, and any reported status. Compute the complete target before making irreversible changes. For the supplied member and gift-wrap order (`01010`), the target is one each of `a`, `b`, and `e`, with all other quantities zero.
2. Compare the current box with the target by count, not just by membership. Identify missing units, duplicates, and unneeded units. No unit can be removed, so surplus units cannot be corrected in this episode.
3. Check that the episode permits further action and that the remaining budget covers one call per missing unit plus one for submission. The supplied empty box needs four calls in total, within its 12-call budget.
4. After each permitted change, reconcile the reported result with the full updated box, status, and remaining calls. If a call is rejected, read the error and reassess before retrying; rejected calls consume budget. Only an open episode permits further action.
5. Use the reserved submission call only after the quantities exactly match the target. A successful submission with status `sealed` confirms closure, not the hidden grade.

## Cautions

Do not infer requirements from item names or assume membership alone qualifies the customer for a tasting sample. Live rewards are hidden, so adding an uncertain item cannot test the policy and risks an irreversible extra. If evidence conflicts, recheck attribute values, quantities, and which historical action earned each reward before committing. With no current action space supplied, keep execution at the level of these checks and decision criteria.

Current observations and environment feedback always override this skill.