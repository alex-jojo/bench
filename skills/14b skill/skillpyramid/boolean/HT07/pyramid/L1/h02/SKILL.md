---
name: ht-ht07-h02
description: |
  **Skill:**
---

Select the correct hotel based on condition **a** (early meeting) and fall back to the default hotel selection mechanism when **a** is false and conditions **b** and **c** are also false.

# Hotel Selection for Early Meeting Condition

## Purpose
Ensure the correct hotel is selected when condition **a** (early meeting) is true, and fall back to the default hotel selection logic when **a** is false and conditions **b** and **c** are false.

## When to Use
Triggered when the lead guest's first meeting occurs strictly before 09:00 on the day after check-in (condition **a** is true) or when **a** is false and conditions **b** and **c** are false.

## Inputs / Expected Context
- Evaluation status of conditions **a**, **b**, and **c**
- Observations of meeting time, arrival time, guest history, and travel method
- Hotel selection process has reached the fallback stage if **a** is false

## Workflow
1. Confirm if condition **a** is true (meeting at 08:45 or earlier).  
   - If true: Apply the specific rule for **a** (not explicitly defined here, but must override the default).  
   - If false: Proceed to check conditions **b** and **c**.  
2. If **a** is false and both **b** and **c** are false:  
   [reuse skill: default-hotel-selection | when: a, b, c all false | provides: default hotel fallback]  
3. If **a** is false but **b** or **c** is true: Apply the corresponding rule for **b** or **c** (not detailed here).

## Verification
- For **a** true: Ensure the hotel selected aligns with **a**'s rule, not the default.  
- For **a** false: Confirm **b** and **c** are false before applying the default hotel selection mechanism.

## Constraints / Guardrails
- Never apply the default when **a** is true.  
- Only use the default when **a**, **b**, and **c** are all false.  
- Requires explicit confirmation of **a**'s status before fallback.

## Output
Correct hotel selection based on **a**'s rule or via the default hotel selection mechanism when **a**, **b**, and **c** are false.
