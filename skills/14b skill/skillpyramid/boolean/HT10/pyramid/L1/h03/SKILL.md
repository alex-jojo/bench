---
name: HT-ht10-h03
description: |
  **Skill for Future Cases:**
---

Evaluate condition **d** (arrival at or after 22:00 on check-in date) to prioritize **Yunbo Hotel**, overriding other conditions when true.  

**Observations from H03:**  
- **True facts:**  
  - **d** (arrival at 23:10 ≥ 22:00)  
  - **e** (first visit)  
  - **c** (5 consecutive nights)  
  - **b** (intercity train)  
- **False facts:**  
  - **a** (meeting at 09:10 > 09:00)  
  - **f** (traveling alone)  

**Instance-Specific Guidance:**  
- Use [reuse skill: single-condition-hotel-selector | when: d is true | provides: select Yunbo Hotel] to override previous incorrect selection of Hechuan Hotel.  
- Confirm **d** is true (arrival ≥22:00) before applying this rule.  
- If **d** is false, defer to other conditions or default logic.  

## Purpose  
Ensure **Yunbo Hotel** is selected when **d** (late arrival) is true, overriding prior incorrect mappings.  

## When to Use  
- When the lead guest arrives at or after 22:00 on the check-in date.  
- When **d** is explicitly true and no higher-priority condition (e.g., **a**) is also true.  

## Inputs / Expected Context  
- **d** (arrival time ≥22:00 on check-in date)  
- Full set of conditions (a-f) for fallback logic if **d** is false.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: d is true | provides: select Yunbo Hotel]  
2. If the reuse skill confirms **d** is true, select **Yunbo Hotel**.  
3. If the reuse skill confirms **d** is false, defer to other conditions or default hotel selection.  

## Verification  
- Confirm **d** is true (arrival ≥22:00) via the reuse skill.  
- Validate **Yunbo Hotel** is selected as the output.  

## Constraints / Guardrails  
- **d** must be evaluated before other conditions (e.g., **a**) per task hierarchy.  
- This skill does not handle scenarios where **d** is false or multiple conditions are true.  

## Output  
- **Yunbo Hotel** when **d** is true.
