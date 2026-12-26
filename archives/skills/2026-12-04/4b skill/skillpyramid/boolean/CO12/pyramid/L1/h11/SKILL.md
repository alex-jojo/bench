---
name: CO-co12-h11
description: |
  Determines team ownership based on file path components using shared logic for condition evaluation.
---

# CO-co12-h11: Team Determination from Path Components

## Purpose
Delegates team ownership determination to a shared logic skill that evaluates file path components according to prioritized conditions.

## When to Use
When analyzing file paths to determine team ownership, use this skill to delegate evaluation to a shared logic component.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
[reuse skill: downward-atomic-extraction-shared-part | when: path analysis | provides: team determination]
The shared logic evaluates the path components in order of priority (a, b, c, d, e) and returns the assigned team.

## Verification
Confirm the team assignment by checking the output of the shared logic skill and ensuring it matches the first true condition in the ordered evaluation.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- The shared skill handles all condition checks and overrides.
- The default team is used only when none of the conditions are met.

## Output
The team assigned based on the first true condition in the ordered evaluation, or the default team if none apply.
