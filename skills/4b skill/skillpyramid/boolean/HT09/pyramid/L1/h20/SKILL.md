---
name: HT-ht09-h20
description: |
  **Skill:**
---

**Skill:**  
If all three conditions (a, b, c) are false and condition **d** (arrival at or after 22:00) is true, the hotel is **Hechuan Hotel**.  

**Explanation:**  
In the provided example, the lead guest arrives by car (b = false), travels alone (f = false), and stays for two nights (c = false). The first meeting starts at 09:10 (a = false), and the arrival is at 23:10 (d = true). Since all three conditions (a, b, c) are false, the default applies. The default is triggered by **d** being true (arrival after 22:00), leading to the selection of **Hechuan Hotel**.  

**Unresolved Alternatives:**  
- If **d** is false (arrival before 22:00), the default might map to a different hotel (e.g., Qinglan Hotel).  
- If **e** (first visit) is true, the hotel selection could vary based on other conditions.  
- The mapping of the default to hotels depends on unobserved factors not captured in this example.  

**Instance-Specific Guidance:**  
Prioritize **Hechuan Hotel** when the default is applied and **d** is true. Verify this rule with additional examples where **d** is true and other conditions are false.

# HT-ht09-h20

## Purpose  
Select the Hechuan Hotel based on the default rule when conditions a, b, c are false and condition d is true.  

## When to Use  
- When conditions a, b, c are false and condition d is true.  
- When condition b (train arrival) is false and d is true.  

## Inputs / Expected Context  
- Conditions a, b, c, d, e, f as defined in the task rules.  
- The lead guest's arrival method and timing.  

## Workflow  
1. Check if condition **b** (train arrival) is true. If yes, reuse [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: select Hechuan Hotel].  
2. If condition **b** is false, check if condition **d** (arrival at or after 22:00) is true. If yes, select **Hechuan Hotel**.  
3. If condition **d** is false, apply the default rule (which may vary based on unobserved factors).  

## Verification  
- Confirm the lead guest's arrival method matches the train criteria.  
- Validate that no other conditions (e.g., a, d) conflict with this rule.  

## Constraints / Guardrails  
- Only applies when condition **b** is false and **d** is true.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Hechuan Hotel** is selected when the default is applied and condition **d** is true.
