---
name: ht-ht09-h08
description: |
  Skill for selecting hotel based on condition evaluation using shared logic
---

# HT-ht09-h08 Hotel Selector

## Purpose
Selects a hotel using sequential condition evaluation logic for instance H08.

## When to Use
When evaluating conditions a, b, c for hotel selection in instance H08.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mappings for conditions a, b, c

## Workflow
[reuse skill: condition-to-hotel-selector | when: conditions a/b/c are evaluated | provides: hotel selection via condition priority]  
1. Evaluate conditions a, b, c in sequence using shared logic.  
2. For this instance:  
   - Condition a: false (meeting at 09:30)  
   - Condition b: false (flight intercity leg)  
   - Condition c: true (three consecutive nights)  
3. Select hotel mapped to condition c.  

## Verification
Confirm the selected hotel matches the mapping for condition c (Hechuan Hotel).

## Constraints / Guardrails
- Conditions must be evaluated in strict order: a → b → c.  
- Default logic only applies if all conditions are false.  
- Must be paired with condition-specific hotel mappings for accurate results.

## Output
"hechuan-hotel"
