---
name: HT-ht09-h03
description: |
  **Skill:**
---

**Skill:**  
When condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the hotel is **not** Songting Hotel.  

**Explanation:**  
In the example, condition **a** was true (meeting at 08:30), and the correct hotel was not Songting Hotel. This indicates that **Songting Hotel** is excluded when **a** is true. However, the exact hotel selection for **a** remains unresolved without additional examples.  

**Unresolved Alternatives:**  
- If **a** is true, the correct hotel could be **Yunbo Hotel**, **Hechuan Hotel**, or **Qinglan Hotel**.  
- The example does not clarify which of these is correct, so further data is needed to finalize the mapping.  

**Instance-Specific Guidance:**  
- Prioritize **condition a** if it is true, but avoid **Songting Hotel** in this case.  
- Verify if other conditions (e.g., **b**, **d**) might override **a** in different scenarios.

# HT-ht09-h03 Rewritten with Reuse Reference

## Purpose  
Select the hotel based on condition **a** (meeting time) while incorporating the rule for train arrivals (condition **b**).

## When to Use  
- When condition **a** is true and no other overriding conditions (e.g., **b**) apply.  
- When condition **b** is true, delegate to the train-arrival rule.  

## Inputs / Expected Context  
- Condition **a** (meeting time) and **b** (arrival method) are evaluated.  
- Other conditions (e.g., **c**, **d**, **e**, **f**) may influence the final decision.  

## Workflow  
1. Check if condition **b** (train arrival) is true.  
   [reuse skill: select-hechuan-on-train-arrival | when: b is true | provides: Hechuan Hotel selection]  
2. If **b** is true, the hotel is **Hechuan Hotel** via the reuse reference.  
3. If **b** is false, check if condition **a** is true.  
4. If **a** is true, the hotel is **not** Songting Hotel.  
5. If **a** is false, proceed with other conditions (e.g., **c**, **d**, **e**, **f**) to determine the hotel.  

## Verification  
- Confirm the lead guest's arrival method (condition **b**) and meeting time (condition **a**) match the criteria.  
- Validate that no conflicting conditions (e.g., **b**) override the rule for **a**.  

## Constraints / Guardrails  
- Only applies when condition **b** is false and condition **a** is true.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Hechuan Hotel** if condition **b** is true. Otherwise, **not Songting Hotel** if condition **a** is true.
