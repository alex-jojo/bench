---
name: HT-ht09-h10
description: |
  **Skill:**
---

**Skill:**  
Determines the hotel based on the first true condition (a-f) using a shared evaluation logic.

# HT-ht09-h10

## Purpose
Applies the shared condition evaluation logic to select the correct hotel based on priority conditions.

## When to Use
- When determining hotel selection via condition prioritization
- When conditions a-f need to be checked in order
- When the first true condition dictates the hotel

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: hotel selection]
2. Use the result from the shared skill to determine the final hotel

## Verification
- Confirm the shared skill correctly identifies the first true condition
- Verify the hotel selection aligns with the condition's rule
- Ensure the default is used when no conditions are true

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
