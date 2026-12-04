---
name: HT-ht07-h12
description: |
  **Skill:**
---

When condition **d** (arrival at or after 22:00 on the check-in date) is true, Qinglan Hotel is explicitly ruled out as the correct selection. This relies on the shared fallback logic for conditions **a**, **b**, and **c** being false.

# Hotel Selection for Late Check-In (Condition d)

## Purpose
Determine that Qinglan Hotel is not the correct selection when condition **d** is true and conditions **a**, **b**, and **c** are all false.

## When to Use
Triggered when condition **d** is explicitly true and conditions **a**, **b**, and **c** are all false.

## Inputs / Expected Context
- Evaluation status of condition **d**
- Confirmation that conditions **a**, **b**, and **c** are false

## Workflow
1. Confirm that condition **d** is true (arrival at or after 22:00 on the check-in date)
2. Verify that conditions **a**, **b**, and **c** are all false
3. [reuse skill: default-hotel-selection | when: conditions a, b, c are false | provides: fallback to Qinglan Hotel]
4. Rule out Qinglan Hotel as the correct selection due to the late arrival time

## Verification
- Confirm condition **d** is true
- Ensure conditions **a**, **b**, and **c** are all false
- Validate that the fallback to Qinglan Hotel is correctly delegated

## Constraints / Guardrails
- Only applies when condition **d** is true and conditions **a**, **b**, **c** are false
- Does not override the default selection logic if conditions **a**, **b**, or **c** are true
- Requires explicit confirmation of fallback delegation

## Output
Qinglan Hotel is explicitly ruled out as the correct selection when condition **d** is true and conditions **a**, **b**, and **c** are false.
