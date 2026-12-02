---
name: HT-ht08-h04
description: |
  Excludes Songting Hotel when conditions a, b, and c are all true
---

# HT-ht08-h04 Hotel Rule

## Purpose
Rejects Songting Hotel as a valid option when conditions `a`, `b`, and `c` are all true.

## When to Use
- When evaluating hotel selection for an itinerary where `a = true`, `b = true`, and `c = true`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that all three conditions are true simultaneously

## Workflow
1. Check if conditions `a`, `b`, and `c` are all true
2. [reuse skill: condition-a-hotel-selector | when: a is true | provides: hotel selection based on condition a]
3. If the selected hotel is "Songting Hotel", reject it as invalid
4. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm "Songting Hotel" is excluded when `a`, `b`, and `c` are all true
- Validate that the reuse reference correctly delegates to condition-a-hotel-selector

## Constraints / Guardrails
- Only applies when all three conditions (`a`, `b`, `c`) are true
- Cannot override hotel selection from condition-a-hotel-selector
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection with "Songting Hotel" explicitly excluded for the a/b/c triple-true case
