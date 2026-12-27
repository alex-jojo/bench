---
name: HT-ht04-h09
description: |
  Selects Songting Hotel when condition a (meeting before 09:00) is true, using shared condition evaluation logic.
---

# Songting Hotel Selection Rule

## Purpose
Selects Songting Hotel when the lead guest's meeting starts strictly before 09:00 on the day after check-in, using shared condition evaluation logic.

## When to Use
- When condition a (meeting before 09:00) is true
- When the shared condition evaluation logic identifies condition a as the first true condition
- When no other conditions override this rule

## Inputs / Expected Context
- Condition a: Meeting starts before 09:00 on day after check-in
- Shared condition evaluation results from [reuse skill: condition-evaluation-hotel-selection | when: any | provides: condition evaluation]

## Workflow
1. [reuse skill: condition-evaluation-hotel-selection | when: any | provides: condition evaluation]
2. If condition a is true (meeting before 09:00), select Songting Hotel
3. If condition a is false, follow the shared skill's default rule for the first true condition

## Verification
- Confirm the shared skill correctly identifies condition a as the first true condition
- Validate that Songting Hotel is selected when condition a is true
- Verify that the default rule is applied when all conditions are false

## Constraints / Guardrails
- Must use the shared skill for condition evaluation
- Only applies when condition a is the first true condition
- Does not override the shared skill's default rule
- Assumes the shared skill correctly evaluates conditions in order

## Output
- Songting Hotel when condition a is true
- Default hotel if all conditions are false (per shared skill rules)
