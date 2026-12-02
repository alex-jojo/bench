---
name: CO-co12-h16
description: |
  Determines team ownership for file paths using a shared logic component.
---

# CO-co12-h16: Team Determination by Path Analysis

## Purpose
Delegates team ownership determination to a shared logic component based on file path conditions.

## When to Use
When assessing team ownership for file paths that follow the specified condition hierarchy.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
[reuse skill: downward-atomic-extraction-shared-part | when: file path analysis | provides: team determination]

## Verification
Confirm the team assignment by checking the first true condition in the ordered evaluation.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- The default team is used only when none of the conditions are met.
- The presence of `generated`, `v2`, or `models` in any directory component may influence the team assignment.

## Output
The team assigned based on the first true condition in the ordered evaluation.
