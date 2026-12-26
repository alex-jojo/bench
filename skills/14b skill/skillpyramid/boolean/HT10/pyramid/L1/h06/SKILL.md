---
name: HT-ht10-h06
description: |
  **Skill for Future Cases**
---

# Skill for Future Cases

## Purpose  
Determine the correct contract hotel when **Condition a** (early morning meeting after check-in) is true, ensuring **Yunbo Hotel** is not selected by delegating to a reusable condition-hotel mapping framework.

## When to Use  
- When evaluating a business trip itinerary where **Condition a** is explicitly true.  
- When verifying that **Yunbo Hotel** is not the correct selection under **Condition a**.  

## Inputs / Expected Context  
- The business trip itinerary with **Condition a** (meeting starts before 09:00 after check-in).  
- The full set of conditions (a-f) for fallback logic.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: Condition a is true | provides: Hechuan Hotel]  
   - Evaluate **Condition a** (meeting starts strictly before 09:00 on the morning after check-in).  
   - If true, select **Hechuan Hotel** (as per task rules) and override other conditions.  
2. If **Condition a** is false, defer to subsequent conditions or the default hotel selection.  

## Verification  
- Confirm **Condition a** is true (e.g., meeting at 08:59).  
- Validate that **Hechuan Hotel** is selected, not **Yunbo Hotel**.  

## Constraints / Guardrails  
- This skill assumes **Condition a** maps to **Hechuan Hotel** (per task rules).  
- Does not handle cases where multiple conditions are true or **Condition a** is false.  

## Output  
- **Hechuan Hotel** when **Condition a** is true, ensuring **Yunbo Hotel** is not selected.
