---
name: HT-ht04-h07
description: |
  **Skill:** Delegates hotel selection to a shared condition evaluation system when the lead guest's first meeting after check-in starts strictly before 09:00 (condition a is true).
---

# Hechuan Hotel Selection Based on Condition a

## Purpose
Delegates hotel selection to a shared condition evaluation system when condition a (meeting before 09:00) is true, ensuring consistent logic across all hotel selection rules.

## When to Use
- When condition a (meeting before 09:00) is true
- When delegating hotel selection to a shared evaluation system
- When the lead guest's first meeting after check-in occurs early in the day

## Inputs / Expected Context
- Condition a: Meeting starts before 09:00 on day after check-in
- Condition-evaluation-hotel-selection: Shared skill for evaluating all six conditions in priority order

## Workflow
1. Check if condition a is true (meeting before 09:00)
2. [reuse skill: condition-evaluation-hotel-selection | when: condition a is true | provides: hotel selection based on first true condition]
3. The shared skill evaluates conditions a-f in order and applies the first true condition's hotel rule
4. If all conditions are false, the default hotel (fourth option) is selected

## Verification
- Confirm that condition a is true before delegating to the shared skill
- Validate that the shared skill returns the correct hotel based on condition a's rule
- Ensure the default is applied when all conditions are false

## Constraints / Guardrails
- Only delegate to the shared skill when condition a is true
- The shared skill must evaluate conditions in strict priority order (a-f)
- Hotel selection must follow the shared skill's logic, not this skill's specific rule
- No conditions can override the evaluation order

## Output
- Hotel contract based on the shared condition evaluation system's result
- Default hotel if all conditions are false
