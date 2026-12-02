---
name: CO-co12-h03
description: |
  Determines team ownership based on file path components using shared logic.
---

# CO-co12-h03

## Purpose
Uses the downward-atomic-extraction-shared-part skill to determine team ownership from file path components.

## When to Use
When analyzing file paths to assign team ownership based on directory structure.

## Inputs / Expected Context
- File path to analyze
- Conditions: payments (sdk/src/payments/), tests (sdk/tests/), generated, v2, models

## Workflow
[reuse skill: downward-atomic-extraction-shared-part | when: evaluate file path for team ownership | provides: team assignment based on path components]

## Verification
Confirm team assignment by checking the first true condition in the ordered evaluation.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- The default team is used only when none of the conditions are met.
- The presence of generated, v2, or models in any directory component may influence the team assignment.

## Output
The team assigned based on the first true condition in the ordered evaluation.
