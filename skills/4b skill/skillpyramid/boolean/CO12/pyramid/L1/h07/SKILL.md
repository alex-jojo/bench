---
name: CO-co12-h07
description: |
  Determines the team for file paths starting with sdk/tests/payments/ by delegating to a shared logic skill.
---

# CO-co12-h07

## Purpose
Identifies the team for file paths in the sdk/tests/payments/ directory by delegating to a shared logic skill.

## When to Use
When evaluating file paths that start with sdk/tests/payments/, use this skill to determine team ownership.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
1. [reuse skill: downward-atomic-extraction-shared-part | when: path starts with sdk/tests/ and next directory is payments | provides: team ownership based on file path components]

## Verification
Confirm the team assignment by checking the first true condition in the ordered evaluation.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- The default team is used only when none of the conditions are met.
- The presence of generated, v2, or models in any directory component may influence the team assignment.

## Output
The team assigned based on the first true condition in the ordered evaluation.
