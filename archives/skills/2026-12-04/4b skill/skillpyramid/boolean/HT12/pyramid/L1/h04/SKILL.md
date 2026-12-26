---
name: HT-ht12-h04
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: ConditionEvaluator | when: condition a is true | provides: hotel selection based on condition a-f priority]  

**Evidence:**  
- The lead guest’s meeting starts at 08:30 (before 09:00), satisfying **a** (true).  
- Other conditions (b, c, d, e, f) are either false or not relevant.  
- Feedback confirms "Qinglan Hotel" as correct.  

**Unresolved Alternatives:**  
- If condition **b** (train arrival) were true, the hotel might differ.  
- The two-night stay (condition **c** false) and early arrival (condition **d** false) do not override **a**.  

**Instance-Specific Guidance:**  
Prioritize **a** when true, as it directly determines the hotel. Conditions **b**, **c**, and **d** are secondary unless **a** is false.

# HT-ht12-h04  

## Purpose  
Select a hotel based on condition a being true, delegating to a general condition evaluator for priority-based logic.

## When to Use  
- When condition a (meeting before 09:00 on the morning after check-in) is true.  
- When the lead guest’s meeting time directly triggers condition a.  

## Inputs / Expected Context  
- Conditions a-f: Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
1. [reuse skill: ConditionEvaluator | when: condition a is true | provides: hotel selection based on condition a-f priority]  
2. If condition a is true, the hotel is **Qinglan Hotel**.  
3. If condition a is false, the general evaluator handles subsequent conditions (b-f) in priority order.  

## Verification  
- Confirm the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when no conditions are true.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in lower-level skills.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
