---
name: ht-11-h08-hotel-selection
description: |
  Selects hotel based on trip conditions using a standardized evaluation sequence
---

# Hotel Selection Based on Trip Conditions

## Purpose
Selects the appropriate hotel by evaluating trip conditions in a strict priority order using a shared condition evaluation skill.

## When to Use
When choosing a hotel for a business trip with specific itinerary conditions, this skill applies the standardized condition evaluation sequence from the shared skill.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation
- Reuse of condition evaluation order from shared skill

## Workflow
[reuse skill: condition-evaluation-order | when: evaluating conditions | provides: strict a→b→c priority]
1. Evaluate conditions a, b, and c in sequence using the shared condition evaluation order
2. Use the first true condition to determine hotel selection from available options
3. If all conditions fail, apply default selection logic for available hotels

## Verification
Confirm the hotel selection aligns with the first true condition in the evaluation sequence as enforced by the reused skill.

## Constraints / Guardrails
- Condition evaluation order is strictly enforced through reuse
- No condition can override the evaluation sequence
- Default selection only applies when all three conditions are false
- Must be used with the condition-evaluation-order skill as a prerequisite

## Output
The hotel selected based on the first true condition in the evaluation sequence
