---
name: HT-ht08-h01
description: |
  Excludes Songting Hotel when condition **b** (train arrival) is true while delegating condition **a** prioritization to the shared skill
---

# HT-ht08-h01 Hotel Selector

## Purpose
Determines the correct hotel when condition **b** (train arrival) is true, excluding Songting Hotel while delegating condition **a** prioritization to the shared skill.

## When to Use
- When condition **b** is true (lead guest arrives by train)
- When evaluating hotel selection in the order of conditions **a → b → c**

## Inputs / Expected Context
- Evaluation of conditions **a**, **b**, and **c** in sequence
- Confirmation that **b** is the first true condition in the evaluation order (if **a** is false)

## Workflow
1. [reuse skill: condition-a-hotel-selector | when: condition **a** is true | provides: prioritized hotel selection for condition **a**]
2. If condition **b** is true and **a** is false:
   - Exclude "Songting Hotel" from consideration
   - Select hotel based on remaining conditions (**b** or **c**)
3. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm "Songting Hotel" is excluded when condition **b** is true
- Validate that condition **a** prioritization is delegated to the shared skill
- Ensure default hotel (Hechuan) is used when all conditions are false

## Constraints / Guardrails
- Cannot override condition **a** prioritization if it is explicitly true
- Must respect the evaluation order (**a → b → c**) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection based on condition **b** (train arrival) with condition **a** prioritization delegated
