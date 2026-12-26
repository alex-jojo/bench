---
name: HT-ht09-h15
description: |
  Determines hotel selection based on priority conditions and default criteria when no conditions are met.
---

# HT-ht09-h15: Hotel Selection with Condition Priority

## Purpose
Selects a hotel using a priority-based condition evaluation system, delegating to a shared logic for condition checking.

## When to Use
- When hotel selection depends on multiple priority conditions
- When the first true condition among a-f determines the hotel
- When default criteria apply when no conditions are met

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: first true condition evaluation]
2. The shared skill evaluates conditions a-f in order, applying the first true condition's hotel rule
3. If no conditions are true, the default hotel is selected based on remaining facts (e, d, f)

## Verification
- Confirm the shared skill correctly identifies the first true condition
- Verify the corresponding hotel is selected for that condition
- Ensure the default is used when no conditions are true
- Validate hotel selection aligns with all constraints

## Constraints / Guardrails
- Conditions must be checked in the specified priority order (a-f)
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist
- Single traveler (f) and first-time visitor (e) factors are considered in default selection

## Output
- Hotel selection based on the first true condition (a-f) or default
