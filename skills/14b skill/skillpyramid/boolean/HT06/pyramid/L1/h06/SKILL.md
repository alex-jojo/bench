---
name: HT-ht06-h06
description: |
  Select hotel based on condition evaluation with fallback to Qinglan Hotel when all conditions are false
---

# Hotel Selection for H06 with Default Fallback

## Purpose
Determine the appropriate hotel for the business trip based on condition evaluation, with a fallback to Qinglan Hotel when all conditions are false

## When to Use
When evaluating hotel selection for a trip with specific conditions (a, c, d, b, e, f) and needing to handle fallback scenarios

## Inputs / Expected Context
- Evaluation of conditions a, c, d, b, e, f
- Trip details including check-in time, meeting time, travel method, and visit status
- Observation that the submitted label Yunbo Hotel was incorrect for this case

## Workflow
1. Evaluate all six conditions (a, c, d, b, e, f)
2. If all six conditions are false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel fallback]
3. If any condition is true, apply the mapping logic:
   - For this instance, condition d (arrival after 22:00) is true
   - However, the submitted label Yunbo Hotel was incorrect
   - This suggests the correct mapping may involve condition e (first visit) or f (≥2 travelers)
4. Based on the evidence, prioritize Hechuan Hotel when condition e (first visit) is true

## Verification
- Confirm all six conditions were evaluated
- Validate that the fallback to Qinglan Hotel is used only when all conditions are false
- Ensure the correct hotel selection aligns with the condition mappings (e.g., Hechuan for e, Yunbo for other conditions)

## Constraints / Guardrails
- Only apply the fallback when all six conditions are explicitly false
- Do not override valid condition mappings that were previously confirmed
- Maintain the observed pattern that Yunbo Hotel is invalid when d is true

## Output
Appropriate hotel selection based on condition evaluation (Hechuan Hotel for e, Qinglan Hotel as fallback when all conditions are false)
