---
name: OD-od11-h02
description: |
  **Skill for Instance H02**
---

**Skill for Instance H02**  
- **Observations**:  
  - `a` (first order) is true, but `d` (subtotal ≥ CNY 200) is false (86 < 200).  
  - `b` (member) is true, but `c` (app) is false (order via Website).  
  - `e` (store-brand item) and `f` (weekend) are both false.  
- **Conditions Evaluation**:  
  - No condition is satisfied (all three are false), so the **default** ("No promotion") applies.  
  - The submitted "Free shipping" is incorrect because none of the conditions trigger it.  
- **Unresolved Alternatives**:  
  - The exact conditions mapping to "Free shipping" are unknown, but they likely require a combination of `c` (app) and `d` (subtotal ≥ 200), or `f` (weekend) and `e` (store-brand item).  
- **Future Guidance**:  
  - If `c` (app) or `d` (subtotal ≥ 200) is true, check for "Free shipping" or "Double points" first.  
  - If all conditions fail, default to "No promotion".  

# Check Merchandise Subtotal for CNY 20 Off Promotion

## Purpose
Determine if the merchandise subtotal (excluding shipping) is at least CNY 200 to trigger the "CNY 20 off" promotion

## When to Use
When evaluating promotion eligibility, specifically for the "CNY 20 off" condition that depends on merchandise subtotal

## Inputs / Expected Context
- Merchandise subtotal value (d)
- Promotion conditions hierarchy (must be checked in order)

## Workflow
1. Retrieve the merchandise subtotal value from the order
2. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: check subtotal for CNY 20 off | provides: boolean result]
3. If the result is true, apply "CNY 20 off" promotion; otherwise, proceed to evaluate other conditions

## Verification
Confirm the subtotal value is correctly calculated and compared against the CNY 200 threshold

## Constraints / Guardrails
- This check only applies to the "CNY 20 off" promotion
- Does not consider other factors like membership status, order channel, or weekend placement
- Must be evaluated in the correct condition order as per task definition

## Output
Boolean result indicating whether the subtotal meets the CNY 200 threshold
