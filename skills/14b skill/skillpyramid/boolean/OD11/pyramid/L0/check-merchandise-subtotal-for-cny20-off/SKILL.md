---
name: check-merchandise-subtotal-for-cny20-off
description: |
  Verify if merchandise subtotal meets CNY 200 threshold for promotion eligibility
---

# Check Merchandise Subtotal for CNY 20 Off Promotion

## Purpose
Determine if the merchandise subtotal (excluding shipping) is at least CNY 200 to trigger the "CNY 20 off" promotion

## When to Use
When evaluating promotion eligibility, specifically for the "CNY 20 off" condition that depends on merchandise subtotal

## Inputs / Expected Context
- Merchandise subtotal value (d)
- Promotion conditions hierarchy (must be checked in order)

## Workflow
1. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating "CNY 20 off" condition | provides: boolean result for subtotal ≥ CNY 200]

## Verification
Confirm the subtotal value is correctly calculated and compared against the CNY 200 threshold

## Constraints / Guardrails
- This check only applies to the "CNY 20 off" promotion
- Does not consider other factors like membership status, order channel, or weekend placement
- Must be evaluated in the correct condition order as per task definition

## Output
Boolean result indicating whether the subtotal meets the CNY 200 threshold
