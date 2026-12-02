---
name: HT-ht08-h15
description: |
  **Skill:**
---

**Skill:**  
If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the **Songting Hotel** is selected. If condition **b** (train arrival) is true, delegate to the train-arrival-to-yunbo-hotel skill.

**Explanation:**  
In the provided example, the lead guest’s first meeting starts at 08:59 (before 09:00), satisfying **a**. This triggers the Songting Hotel as the correct choice. However, when condition **b** (train arrival) is true, the hotel selection is overridden by the train-arrival-to-yunbo-hotel rule. This ensures consistency with the validated shared operation.

**Unresolved Alternatives:**  
- If **a** is false, the hotel selection depends on other conditions (e.g., **b** for train arrivals or **c** for 3+ nights).  
- The role of **d**, **e**, and **f** (hotel arrival time, first visit, group size) remains unclear in this scenario, as they were not critical to the example’s decision.  

**Instance-Specific Guidance:**  
Prioritize **a** when the meeting time is before 09:00. If **a** is false, evaluate **b** (train arrivals) next. If **b** is true, delegate to the train-arrival-to-yunbo-hotel skill. Otherwise, proceed with other conditions.

# HT-ht08-h15 (Rewritten)

## Purpose  
Select Songting Hotel when condition **a** is true. If condition **b** (train arrival) is true, delegate to the train-arrival-to-yunbo-hotel skill.

## When to Use  
- When condition **a** is true (meeting before 09:00)  
- When condition **b** is true (train arrival) and **a** is false  

## Inputs / Expected Context  
- Condition **a** is true (meeting before 09:00)  
- Condition **b** is true (train arrival)  
- Other conditions (c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition **a** is true.  
   - If true, select **Songting Hotel**.  
2. If **a** is false, check if condition **b** is true.  
   - If true, reuse [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection].  
3. If **b** is false, evaluate other conditions (c, d, e, f) as per the default.  

## Verification  
- Confirm condition **a** is true (meeting before 09:00) or condition **b** is true (train arrival).  
- Ensure the selected hotel matches the validated rule for condition **a** or **b**.  

## Constraints / Guardrails  
- Only applicable when condition **a** is true or condition **b** is true (train arrival).  
- Overrides other conditions if **b** is the first valid criterion.  
- Does not apply to flights, buses, or cars (condition **b** is false).  

## Output  
**Songting Hotel** when condition **a** is true. **Yunbo Hotel** when condition **b** is true (train arrival) and **a** is false.
