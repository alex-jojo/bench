---
name: HT-ht09-h06
description: |
  **Skill Extracted:** When condition a is true, the hotel is not Songting. Delegates to a shared condition-evaluation skill for comprehensive hotel selection logic.
---

# HT-ht09-h06: Hotel Selection Based on Condition A

## Purpose
Determines hotel selection when condition a (meeting before 09:00 on check-in day +1) is true, delegating to a shared condition-evaluation skill for broader logic.

## When to Use
- When condition a is true and needs to be evaluated against hotel rules
- When the shared condition-evaluation skill is available for comprehensive hotel selection

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Reuse reference to evaluate-first-true-condition-for-hotel

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f are evaluated | provides: hotel selection logic]
2. If condition a is true, the hotel is not Songting (per specific rule)
3. If no conditions are true, use default hotel

## Verification
- Confirm the shared skill correctly identifies the first true condition
- Validate hotel selection aligns with condition a's rule
- Ensure default is used when no conditions apply

## Constraints / Guardrails
- Shared skill must evaluate conditions in priority order (a-f)
- Specific rule for condition a must remain valid
- Default hotel must be explicitly defined
- No conflicting condition logic in the shared skill

## Output
- Hotel selection based on condition a or default
