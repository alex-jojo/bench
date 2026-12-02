---
name: HT-ht09-h01
description: |
  Determines hotel selection based on the first true condition (a-f) when the lead guest's final intercity leg is a train.
---

# HT-ht09-h01: Train Arrival Hotel Selection

## Purpose
Selects the appropriate hotel based on the first true condition (a-f) when the lead guest's final intercity leg is a train.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true)
- When evaluating hotel selection criteria
- When conditions a-f need to be checked in priority order

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: train arrival | provides: hotel selection]
2. The shared skill evaluates conditions a-f in order and returns the hotel based on the first true condition.
3. The result from the shared skill determines the final hotel selection.

## Verification
- Confirm the shared skill correctly evaluates conditions a-f in priority order
- Verify the hotel selection aligns with the first true condition's rule
- Ensure the default hotel is used when no conditions are true

## Constraints / Guardrails
- Conditions must be checked in the specified order (a-f)
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
