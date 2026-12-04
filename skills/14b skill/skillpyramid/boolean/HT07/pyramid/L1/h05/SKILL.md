---
name: HT-ht07-h05
description: |
  Select Songting Hotel when condition **a** is true, with fallback to Qinglan Hotel when conditions **a**, **b**, and **c** are all false.
---

# Hotel Selection Rule for Songting Hotel

## Purpose
Select Songting Hotel when condition **a** is true, with fallback to Qinglan Hotel when conditions **a**, **b**, and **c** are all false.

## When to Use
Triggered when:
- Condition **a** is true (meeting starts before 09:00 the day after check-in)
- Or, if **a** is false, and conditions **a**, **b**, and **c** are all false (default fallback)

## Inputs / Expected Context
- Evaluation status of conditions **a**, **d**, and **e**
- Evaluation status of conditions **b** and **c**
- Hotel selection process has reached the fallback stage after checking **a**, **d**, and **e**

## Workflow
1. Confirm condition **a** is true → select **Songting Hotel**
2. If **a** is false, check if condition **d** is true → select **Yunbo Hotel**
3. If **a** and **d** are false, check if condition **e** is true → select **Hechuan Hotel**
4. If **a**, **d**, and **e** are all false, [reuse skill: default-hotel-selection | when: fallback | provides: Qinglan Hotel selection]

## Verification
- For **Songting Hotel**: Confirm **a** is true and no higher-priority conditions (**d**, **e**) are true
- For Qinglan Hotel fallback: Confirm **a**, **b**, and **c** are all false and no other conditions (**d**, **e**) are true

## Constraints / Guardrails
- Only applies when **a** is the first true condition in the ordered sequence
- Default fallback requires explicit confirmation that **a**, **b**, and **c** are all false
- Does not override conditions **d** or **e** if they are true

## Output
- **Songting Hotel** if **a** is true
- **Qinglan Hotel** if **a**, **b**, and **c** are all false and no other conditions (**d**, **e**) are true
