---
name: HT-ht10-h14
description: |
  **Revised Skill for Instance H14 with Condition Evaluation Delegation**
---

# HT-HT10-H14 - Condition Evaluation for Hotel Selection

## Purpose  
Determine the correct contract hotel for business trip H14 by evaluating the composite condition **a AND c** (early meeting + three consecutive nights) and delegating the evaluation to the shared `single-condition-hotel-selector` skill for clarity and reuse.

## When to Use  
- When the lead guest arrives by train (b = true) and the meeting starts strictly before 09:00 on the day after check-in (a = true).  
- When the booking covers at least three consecutive nights (c = true).  
- When the initial hotel selection (Hechuan Hotel) is ruled out due to condition mismatch.

## Inputs / Expected Context  
- The specific conditions **a**, **c**, and **b** (early meeting, three nights, train arrival).  
- The full set of conditions (a-f) for fallback logic if the primary condition is false.  
- The `single-condition-hotel-selector` skill for evaluating individual conditions.

## Workflow  
1. Evaluate condition **a** (early meeting) using the [reuse skill: single-condition-hotel-selector | when: a = true | provides: hotel selection based on early meeting]. If true, select the associated hotel (e.g., Hechuan Hotel).  
2. If **a** is false, evaluate condition **c** (three consecutive nights) using the [reuse skill: single-condition-hotel-selector | when: c = true | provides: hotel selection based on three-night booking]. If true, select the associated hotel (e.g., Qinglan Hotel).  
3. If neither **a** nor **c** is true, defer to the default hotel selection or other conditions in the hierarchy.  

## Verification  
- Confirm **a** and **c** are true (early meeting + three nights).  
- Validate that the `single-condition-hotel-selector` correctly maps the condition to the appropriate hotel.  
- Ensure the selected hotel is not Hechuan Hotel in this case, as it was ruled out by the task rules.

## Constraints / Guardrails  
- The `single-condition-hotel-selector` must be used for individual condition evaluation.  
- This skill does not handle scenarios where multiple conditions are true or the condition is false.  
- The fallback logic must respect the task hierarchy and default rules.

## Output  
- The specific hotel (e.g., Qinglan Hotel) when the associated condition (**a AND c**) is true and Hechuan Hotel is ruled out.
