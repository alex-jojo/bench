---
name: HT-ht09-h02
description: |
  **Skill:**
---

**Skill:**  
If a meeting starts strictly before 09:00 on the morning after check-in (condition a is true), the **Songting Hotel** is selected. This applies when the lead guest is alone (f is false), the first visit (e is true), and the arrival is at or after 22:00 (d is true).  

**Observations:**  
- **Condition a** is true (meeting at 08:30, before 09:00).  
- **Condition b** is true (high-speed train), but a is evaluated first.  
- **Condition d** is true (arrival at 22:30), but a is prioritized.  
- **Condition f** is false (only one person), but a overrides it.  

**Unresolved Alternative:**  
If a is false, the selection depends on condition b (train → Yunbo Hotel) or d (arrival ≥22:00 → Hechuan Hotel), but the example confirms a's priority.  

**Instance-Specific Guidance:**  
Prioritize **condition a** (meeting time) over other conditions. If a is true, **Songting Hotel** is the correct choice.

# HT-ht09-h02

## Purpose  
Select the appropriate hotel based on the lead guest's arrival method and other conditions, with a reuse reference for train arrivals.

## When to Use  
- When condition **a** (meeting before 09:00) is true.  
- When condition **b** (train arrival) is true, delegate to the specialized train arrival rule.  
- When other conditions (c, d, e, f) apply.

## Inputs / Expected Context  
- Condition **a** (meeting time) is true.  
- Condition **b** (train arrival) is true, triggering the reuse reference.  
- Other conditions (c, d, e, f) are evaluated if a is false.

## Workflow  
1. Check if the lead guest's final intercity leg is a train (condition **b** is true).  
2. If true, [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel].  
3. Else, check if a is true. If true, select **Songting Hotel**.  
4. Else, check condition c (hotel covers at least three nights). If true, select **Hechuan Hotel**.  
5. Else, check condition d (arrival at or after 22:00). If true, select **Hechuan Hotel**.  
6. Else, check condition e (first visit). If true, select **Yunbo Hotel**.  
7. Else, select **Qinglan Hotel** as the default.

## Verification  
- Confirm the lead guest's arrival method matches the train criteria.  
- Validate that no other conditions (e.g., a, d) conflict with the reuse reference.  

## Constraints / Guardrails  
- Only applies when condition **a** is true or condition **b** is true (via reuse).  
- Overrides other rules if condition **a** is evaluated first.  

## Output  
**Songting Hotel** if condition a is true; **Hechuan Hotel** if condition b is true (via reuse), or based on other conditions.
