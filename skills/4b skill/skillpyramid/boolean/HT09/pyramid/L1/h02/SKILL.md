---
name: HT-ht09-h02
description: |
  **Skill:**
---

**Skill:**  
Delegates hotel selection to a shared evaluation logic that checks conditions a-f in priority order, using the first true condition to determine the hotel.

# HT-ht09-h02 - Hotel Selection with Condition Priority

## Purpose
Selects the appropriate hotel based on the first true condition (a-f) evaluated in order, leveraging a shared evaluation logic.

## When to Use
- When hotel selection depends on multiple priority conditions
- When conditions a-f must be checked in a specific order
- When reusing a standardized evaluation process

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: hotel selection]
2. Use the output hotel from the shared evaluation

## Verification
- Confirm the shared skill correctly identifies the first true condition
- Verify the hotel matches the condition's rule
- Ensure the default is used when no conditions are true

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
