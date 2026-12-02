---
name: CO-co12-h15
description: |
  Determines team ownership for file paths using shared logic for directory component analysis.
---

# CO-co12-h15: File Path Team Determination

## Purpose
Uses shared logic to determine team ownership based on file path directory components.

## When to Use
When analyzing file paths to assign team ownership, use this skill to delegate analysis to the shared component logic.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
[reuse skill: downward-atomic-extraction-shared-part | when: evaluating file path for team ownership | provides: team assignment based on conditions]

## Verification
Confirm team assignment by checking the first true condition in the ordered evaluation process.

## Constraints / Guardrails
- Conditions are evaluated in the specified order
- The default team is used only when none of the conditions are met
- The shared skill handles all directory component analysis

## Output
The team assigned based on the first true condition in the ordered evaluation
