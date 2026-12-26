---
name: HT-ht08-h16
description: |
  **Skill Induction for Instance H16** with shared atomic condition checks
---

# Skill Induction for Instance H16
## Purpose
Determine that Hechuan Hotel is invalid when conditions **a**, **b**, and **d** are all true (early meeting, train arrival, late arrival).

## When to Use
When evaluating hotel options for a trip with specific arrival and meeting constraints.

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting start time on the morning after check-in
- Lead guest's final intercity travel mode
- Hotel arrival date and time
- Lead guest's travel history
- Total number of travelers

## Workflow
1. [reuse skill: atomic-condition-check | when: check condition a | provides: condition a result]
2. [reuse skill: atomic-condition-check | when: check condition b | provides: condition b result]
3. [reuse skill: atomic-condition-check | when: check condition d | provides: condition d result]
4. If all three conditions (**a**, **b**, **d**) are true, rule out Hechuan Hotel as the correct choice.
5. Consider unresolved alternatives (Songting, Yunbo, Qinglan) if **a**, **b**, or **d** takes precedence.

## Verification
- Confirm **a** via atomic-condition-check with condition identifier 'a'.
- Validate **b** via atomic-condition-check with condition identifier 'b'.
- Confirm **d** via atomic-condition-check with condition identifier 'd'.
- Ensure Hechuan Hotel is excluded when **a**, **b**, and **d** are simultaneously true.

## Constraints / Guardrails
- Assumes accurate meeting time, travel mode, and arrival time data.
- Does not validate conditions **c**, **e**, or **f** in this instance.
- Hechuan Hotel is excluded only when **a**, **b**, and **d** are simultaneously true.

## Output
Hotel selection guidance: Hechuan Hotel is invalid under conditions **a**, **b**, and **d** being true.
