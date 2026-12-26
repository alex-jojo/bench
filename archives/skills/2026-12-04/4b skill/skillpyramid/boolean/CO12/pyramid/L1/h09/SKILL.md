---
name: CO-co12-h09
description: |
  Determines the correct team for file paths using a shared logic component.
---

# CO-co12-h09

## Purpose
Determines the correct team for file paths by delegating to a shared logic component.

## When to Use
When evaluating file paths to determine team ownership, use this skill to delegate the logic to a shared component.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
[reuse skill: downward-atomic-extraction-shared-part | when: analyzing file path | provides: team ownership determination]
The shared component evaluates the file path against the defined conditions in order, returning the correct team assignment.

## Verification
Confirm the team assignment by checking the output of the shared component and ensuring it matches the expected team based on the file path.

## Constraints / Guardrails
- The shared component is used exclusively for team determination logic.
- The original logic is replaced with a reuse reference to ensure consistency and maintainability.
- The shared component's conditions are evaluated in the specified order.

## Output
The team assigned based on the file path analysis, determined by the shared component.
