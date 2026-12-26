---
name: CO-co12-h18
description: |
  Determines team ownership based on file path components using shared logic.
---

# CO-co12-h18

## Purpose
Identifies the team ownership for a file path by delegating to a shared logic skill.

## When to Use
When evaluating file paths to determine team ownership, use this skill to delegate to the shared logic implementation.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
[reuse skill: downward-atomic-extraction-shared-part | when: evaluating file path for team ownership | provides: team assignment based on path components]

## Verification
Confirm the team assignment by checking the first true condition in the ordered evaluation.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- The default team is used only when none of the conditions are met.
- The presence of `generated`, `v2`, or `models` in any directory component may influence the team assignment.

## Output
The team assigned based on the first true condition in the ordered evaluation.
