---
name: CO-co12-h14
description: |
  Determines team ownership based on file path components using shared logic.
---

# CO-co12-h14

## Purpose
Delegates team ownership determination to a shared utility skill for consistent path analysis.

## When to Use
When analyzing file paths to identify team ownership, use this skill to offload logic to a shared component.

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
