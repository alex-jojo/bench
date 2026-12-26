---
name: CO-co12-h04
description: |
  Determines team ownership based on file path components using shared logic
---

# CO-co12-h04

## Purpose
Identifies team ownership for file paths by delegating to a shared capability that evaluates directory components according to predefined conditions.

## When to Use
When analyzing file paths to determine team ownership, use this skill to delegate the evaluation to a shared implementation.

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
[reuse skill: downward-atomic-extraction-shared-part | when: evaluating file path conditions | provides: team assignment based on first true condition]

## Verification
Confirm the team assignment by checking the first true condition in the ordered evaluation process.

## Constraints / Guardrails
- Conditions are evaluated in the specified order
- The default team is used only when none of the conditions are met
- The shared skill handles all condition checks and team mapping

## Output
The team assigned based on the first true condition in the ordered evaluation
