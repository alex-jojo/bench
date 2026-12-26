---
name: HT-ht07-h18
description: |
  **Skill Induction for Instance H18 with Default Reuse**
---

# HT-ht07-h18 Hotel Selection

## Purpose
Select the correct hotel based on condition evaluation order, with a fallback to the default Qinglan Hotel when no conditions are met.

## When to Use
Use this skill when evaluating hotel selection for a business trip, particularly when condition **a** (meeting before 09:00) is true, or when no conditions are met.

## Inputs / Expected Context
- Condition **a** (meeting before 09:00) is true.
- Condition **d** (arrival after 22:00) is true.
- Conditions **e** (first visit) and **f** (multiple travelers) are false.
- Ordered condition evaluation (a → b → c → default).

## Workflow
1. Evaluate conditions in order: **a** → **b** → **c** → default.
2. If **a** is true, select the hotel associated with **a** (not Qinglan Hotel).
3. If **a** is false, check **b**, **c**, and other conditions in sequence.
4. If none of the conditions are true, [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: default hotel selection].

## Verification
- Confirm **a** is true and overrides other conditions.
- Validate that the selected hotel aligns with historical feedback (e.g., not Qinglan for **a**).
- Ensure the default skill is only reused when all conditions are explicitly false.

## Constraints / Guardrails
- This skill assumes condition evaluation order is strictly enforced.
- The default Qinglan Hotel is only selected when no conditions are met.
- Condition **a** takes precedence over **d** and other conditions.

## Output
The correct hotel is selected based on the first true condition in the evaluation sequence. If no conditions are true, Qinglan Hotel is selected via the default fallback.
