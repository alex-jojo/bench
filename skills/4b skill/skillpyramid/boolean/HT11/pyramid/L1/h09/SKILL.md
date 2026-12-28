---
name: HT-ht11-h09
description: |
  **Skill:**
---

**Skill:**  
If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the hotel is **Yunbo Hotel**. If condition **a** is false, check the shared hotel selection rule for **Hechuan Hotel** when conditions **c** (3 nights) or **b** (train arrival) are true. Otherwise, follow default rules.

# HT-ht11-h09 - Yunbo Hotel Selection with Shared Logic

## Purpose  
Selects Yunbo Hotel when condition **a** is true. If **a** is false, delegates to the shared Hechuan Hotel selection logic for conditions **c** or **b**.

## When to Use  
- Condition **a** is true (meeting before 09:00).  
- Condition **a** is false, but conditions **c** (3 nights) or **b** (train arrival) are true.  

## Inputs / Expected Context  
- Condition **a** (boolean): Meeting time relative to check-in.  
- Condition **c** (boolean): Booking covers at least three nights.  
- Condition **b** (boolean): Lead guest's final intercity leg is a train.  

## Workflow  
1. Check if condition **a** is true. If yes, select **Yunbo Hotel**.  
2. If **a** is false, evaluate the shared hotel selection rule:  
   - If **c** or **b** is true, [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: conditions c or b are true | provides: selects Hechuan Hotel based on c or b].  
   - If neither **c** nor **b** is true, follow default hotel selection rules.  

## Verification  
- Confirm condition **a** is true for Yunbo Hotel.  
- Ensure the shared skill is used when **c** or **b** is true.  
- Validate that default rules apply only when all conditions fail.  

## Constraints / Guardrails  
- Prioritizes **a** over shared logic when true.  
- Only delegates to shared skill when **a** is false and **c**/**b** are true.  
- Assumes the shared skill handles conditions **c** and **b** correctly.  

## Output  
The contract hotel is **Yunbo Hotel** if condition **a** is true; otherwise, **Hechuan Hotel** if conditions **c** or **b** are true.
