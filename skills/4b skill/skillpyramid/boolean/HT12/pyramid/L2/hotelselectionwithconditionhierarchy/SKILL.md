---
name: HotelSelectionWithConditionHierarchy
description: |
  A high-level framework for condition-based hotel selection, prioritizing specific overrides (e.g., d overrides a) while maintaining strict condition evaluation order and default fallbacks.
---

# Hotel Selection with Condition Hierarchy  

## Purpose  
Define a reusable pattern for hotel selection that evaluates conditions in a strict order, with explicit override rules (e.g., d overrides a), while preserving task constraints and default fallbacks.  

## When to Use  
- When selecting hotels based on multiple conditional rules with priority hierarchies.  
- When a higher-priority condition explicitly overrides a lower-priority one.  
- When conditions depend on task-specific facts (e.g., arrival time, meeting time, first visit).  

## Inputs / Expected Context  
- Six conditional facts: a (meeting before 09:00), b (train arrival), c (three nights), d (arrival after 22:00), e (first visit), f (multiple travelers).  
- Condition evaluation order: a → b → c → d → e → f.  
- Override rules: d overrides a when both are true.  

## Workflow  
1. Evaluate conditions in sequence: a, b, c, d, e, f.  
2. If **d is true** and **a is also true**, **d overrides a** and select Hechuan Hotel.  
3. If **d is true** and is the first true condition (e.g., a is false), select Hechuan Hotel.  
4. If **d is false**, evaluate the first true condition among a, b, c, e, f:  
   - **a** → select Songting Hotel.  
   - **b** → select Songting Hotel.  
   - **c** → select Qinglan Hotel.  
   - **e** → select Hechuan Hotel.  
   - **f** → select Hechuan Hotel.  
5. If all conditions are false, use the default (Qinglan Hotel).  

## Verification  
- Confirm that **d overrides a** when both are true.  
- Validate that **Hechuan Hotel** is selected for d-based scenarios.  
- Ensure condition evaluation order aligns with task constraints.  

## Constraints / Guardrails  
- Prioritize **d** over **a** when both are true.  
- Maintain condition evaluation order as per the task definition.  
- Avoid conflicts between d and other conditions unless explicitly overridden.  

## Output  
- **Hechuan Hotel** if d is true and overrides a, or d is the first true condition.  
- **Songting Hotel** if b is true or a is true (when d is false).  
- **Qinglan Hotel** if c is true, e/f are true, or all conditions are false.  
- Default (Qinglan Hotel) if all conditions are false.
