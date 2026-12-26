---
name: HT-ht01-h17
description: |
  **Instance-Specific Hotel Selection for H17 with Condition Evaluation Delegation**
---

# Instance-Specific Hotel Selection for H17

## Purpose
Determine the correct hotel for business trip H17 by reusing the condition evaluation framework and applying instance-specific hotel mapping rules.

## When to Use
When processing business trip H17 with known condition b (train leg) as true and all other conditions (a, c, d, e, f) as false.

## Inputs / Expected Context
- Business trip itinerary for H17 with explicit condition states
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Reuse access to `evaluate-conditions-for-hotel-selection` skill

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]
2. Confirm the returned condition is **b** (train travel) as per instance-specific context
3. Apply instance-specific hotel mapping: 
   - Rule out "Songting Hotel" as previously invalid for this case
   - Select from remaining options (Yunbo, Hechuan, Qinglan) based on internal mapping logic

## Verification
- Confirm condition evaluation returns **b** as the first true condition
- Validate "Songting Hotel" is excluded per instance-specific rules
- Ensure selection matches the hotel mapped to condition **b** in this instance

## Constraints / Guardrails
- Only applicable to business trip H17 with known condition states
- Cannot handle other condition combinations or hotel mappings
- Assumes "Songting Hotel" is invalid for this specific case

## Output
The correct hotel selection for H17 (Yunbo, Hechuan, or Qinglan) based on condition **b** and instance-specific rules
