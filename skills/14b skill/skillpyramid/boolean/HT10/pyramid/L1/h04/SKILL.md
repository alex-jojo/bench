---
name: HT-ht10-h04
description: |
  **Skill Induction:**
---

**Skill Induction:**  
[reuse skill: single-condition-hotel-selector | when: condition **a** is true | provides: hotel selection based on condition **a**]  

**Instance-Specific Guidance:**  
Trigger the [reuse skill: single-condition-hotel-selector] with condition **a** (early morning meetings) mapped to Qinglan Hotel. This skill exclusively handles condition **a** evaluation, deferring other conditions (e.g., **d**, **e**) to their respective dedicated skills.

## Purpose  
Select Qinglan Hotel when condition **a** (early morning meetings) is true, using the shared single-condition-hotel-selector logic.

## When to Use  
- When evaluating hotel selection for a business trip where condition **a** (early morning meetings) is explicitly true.  

## Inputs / Expected Context  
- The specific condition **a** (meeting starts strictly before 09:00 on the morning after check-in).  
- The hotel associated with condition **a** (Qinglan Hotel).  
- The full set of conditions (a-f) for fallback logic if **a** is false.  

## Workflow  
1. Evaluate condition **a** (meeting starts strictly before 09:00 on the morning after check-in).  
2. If **a** is true, trigger the [reuse skill: single-condition-hotel-selector] to select Qinglan Hotel.  
3. If **a** is false, defer to the next condition in the hierarchy or the default hotel selection via the shared skill.  

## Verification  
- Confirm condition **a** is true (e.g., meeting at 08:59).  
- Validate Qinglan Hotel is selected as the output when **a** is true.  

## Constraints / Guardrails  
- This skill only evaluates condition **a**; other conditions are handled by their dedicated skills.  
- The shared single-condition-hotel-selector must be called with the exact condition-hotel mapping for **a**.  

## Output  
- Qinglan Hotel when condition **a** is true; otherwise, defer to fallback logic via the shared skill.
