---
name: CO-co12-h20
description: |
  Determines the team for paths starting with `sdk/tests/` by delegating to a shared logic skill.
---

# CO-co12-h20

## Purpose
Identifies the correct team for paths in `sdk/tests/` by delegating to a shared path analysis skill.

## When to Use
When evaluating paths in `sdk/tests/` to determine team ownership, use this skill to delegate analysis to a shared logic component.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
[reuse skill: downward-atomic-extraction-shared-part | when: evaluating file path | provides: team determination based on path components]

## Verification
Confirm the team assignment by checking the first true condition in the ordered evaluation.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- The default team is used only when none of the conditions are met.
- The presence of `generated`, `v2`, or `models` in any directory component may influence the team assignment.

## Output
The team assigned based on the first true condition in the ordered evaluation.
