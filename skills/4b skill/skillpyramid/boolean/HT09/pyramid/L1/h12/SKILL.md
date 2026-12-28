---
name: HT-ht09-h12
description: |
  **Skill:**
---

**Skill:**  
If the lead guest arrives by train (condition b is true), the hotel is **Hechuan Hotel**.  

**Explanation:**  
In the provided example, the lead guest arrived by train (b = true), and the first true condition (b) triggers the selection of **Hechuan Hotel**. This aligns with the rule that trains (not buses, flights, or cars) satisfy condition b, which prioritizes the hotel choice based on the final intercity leg.  

**Unresolved Alternatives:**  
- If condition c (3+ nights) is also true, it is not tested in this case, so its impact on hotel selection remains unclear.  
- The default (d) applies only if none of the conditions a, b, c are true, but this scenario does not require it.  

**Instance-Specific Guidance:**  
- Always prioritize condition b (train arrival) over others if true.  
- Confirm that the arrival time meets condition d (22:00 cutoff) if applicable.  
- Ensure that the lead guest’s first visit (e) and solo travel (f) do not conflict with condition priorities.

# HT-ht09-h12 (Rewritten)

## Purpose  
Select the Hechuan Hotel when the lead guest's final intercity leg is a train, as confirmed by the task rules.  

## When to Use  
- When condition **b** (train arrival) is true.  
- When no other conditions (a, c, d, e, f) override this rule.  

## Inputs / Expected Context  
- Condition **b** (train arrival) is true.  
- Other conditions (a, c, d, e, f) are irrelevant in this case.  

## Workflow  
1. Check if the lead guest's final intercity leg is a train (condition **b** is true).  
2. [reuse skill: select-hechuan-on-train-arrival | when: b is true | provides: select Hechuan Hotel]  
3. Delegate hotel selection to the specialized skill for train arrivals.  

## Verification  
- Confirm the lead guest's arrival method matches the train criteria.  
- Validate that no other conditions (e.g., a, d) conflict with this rule.  

## Constraints / Guardrails  
- Only applies when condition **b** is true.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Hechuan Hotel** is selected when the lead guest arrives by train.
