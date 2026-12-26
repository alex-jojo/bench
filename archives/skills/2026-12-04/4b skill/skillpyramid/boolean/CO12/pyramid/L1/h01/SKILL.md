---
name: CO-co12-h01
description: |
  Determines team ownership based on file path components using shared logic.
---

# CO-co12-h01

## Purpose
Delegates team ownership determination to a shared skill that evaluates file path components according to predefined conditions.

## When to Use
When assessing file paths to assign team ownership, use this skill to leverage a reusable, condition-based evaluation mechanism.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
[reuse skill: downward-atomic-extraction-shared-part | when: evaluating file path components | provides: team ownership determination]

## Verification
Confirm the team assignment by checking the first true condition in the ordered evaluation.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- The default team is used only when none of the conditions are met.
- The presence of `generated`, `v2`, or `models` in any directory component may influence the team assignment.

## Output
The team assigned based on the first true condition in the ordered evaluation.
