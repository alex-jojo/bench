---
name: HT-ht12-h07
description: |
  **Skill Induction for Instance H07 using shared evaluation logic**
---

# Evaluate Conditions for Hotel Selection (Instance H07)

## Purpose
Delegate hotel selection to the shared condition-evaluation mechanism, which follows strict priority order (a → b → c → d → e → f) to determine the correct hotel mapping.

## When to Use
When processing a business trip itinerary for Instance H07, where the shared evaluation logic must be applied to determine hotel selection based on condition priority.

## Inputs / Expected Context
- Business trip itinerary with observations about:
  - Meeting times after check-in (condition a)
  - Lead guest's final intercity transportation (condition b)
  - Booking duration (condition c)
  - Hotel arrival time (condition d)
  - First visit status (condition e)
  - Number of travelers (condition f)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: evaluating hotel selection | provides: condition-based hotel mapping]

## Verification
- Confirm that the shared skill is used for condition evaluation.
- Ensure the evaluation order is strictly enforced (a → b → c → d → e → f).
- Validate that the correct hotel is selected based on the first true condition.

## Constraints / Guardrails
- The shared evaluation logic must be used exclusively for hotel selection.
- No manual overrides to condition priority are allowed.
- The default hotel (Qinglan Hotel) is used only when all conditions are false.

## Output
The hotel name (Songting, Yunbo, Hechuan, or Qinglan) determined by the shared condition-evaluation logic.
