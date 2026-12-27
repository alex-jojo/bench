---
name: HechuanHotelSelector
description: |
  A unified skill that selects Hechuan Hotel based on condition d (arrival after 22:00) overriding condition a (meeting before 09:00) when both are true, while preserving condition evaluation order and other rules from source skills.
---

# HechuanHotelSelector  

## Purpose  
Select the correct hotel based on condition evaluation order, with condition d (arrival after 22:00) overriding condition a (meeting before 09:00) when both are true.  

## When to Use  
- When condition d is true and condition a is also true.  
- When condition d is true and is the first true condition.  
- When other conditions (b, c, e, f) are true and not overridden by d.  

## Inputs / Expected Context  
- Six facts: a (meeting before 09:00), b (train arrival), c (three nights), d (arrival after 22:00), e (first visit), f (multiple travelers).  
- Condition evaluation order: a → b → c → d → e → f.  

## Workflow  
1. Evaluate conditions in order: a, b, c, d, e, f.  
2. If **d is true** and **a is also true**, **d overrides a**, and select **Hechuan Hotel**.  
3. If **d is true** and is the first true condition (e.g., a is false), select **Hechuan Hotel**.  
4. If **d is false**, evaluate the first true condition among a, b, c, e, f:  
   - **a** → select based on a’s rule (e.g., Songting or Qinglan).  
   - **b** → select **Songting Hotel**.  
   - **c** → select **Qinglan Hotel**.  
   - **e** → select **Hechuan Hotel**.  
   - **f** → select **Hechuan Hotel**.  
5. If all conditions are false, use the default (e.g., **Qinglan Hotel**).  

## Verification  
- Confirm that **d overrides a** when both are true.  
- Validate that **Hechuan Hotel** is selected for d-based scenarios.  
- Ensure condition evaluation order aligns with source skills.  

## Constraints / Guardrails  
- Prioritize **d** over **a** when both are true.  
- Maintain condition evaluation order as per the task definition.  
- Avoid conflicts between d and other conditions unless explicitly overridden.  

## Output  
- **Hechuan Hotel** if d is true and overrides a, or d is the first true condition.  
- **Songting Hotel** if b is true.  
- **Qinglan Hotel** if c is true or e/f are true.  
- Default (e.g., **Qinglan Hotel**) if all conditions are false.
