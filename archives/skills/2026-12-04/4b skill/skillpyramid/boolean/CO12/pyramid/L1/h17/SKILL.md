---
name: CO-co12-h17
description: |
  Determines team ownership for test files based on path components
---

# CO-co12-h17

## Purpose
Identifies the correct team for test files using path analysis and reuse of shared logic

## When to Use
When evaluating test file paths to determine team ownership, use this skill to delegate analysis to a shared component

## Inputs / Expected Context
- File path to analyze
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)

## Workflow
1. [reuse skill: downward-atomic-extraction-shared-part | when: analyzing test file path | provides: team assignment]
2. Use the team returned from the shared component for final determination

## Verification
Confirm the team assignment by checking the shared component's output and ensuring it matches the first true condition in the ordered evaluation

## Constraints / Guardrails
- Delegates path analysis to a shared component for consistent team determination
- Maintains original workflow structure while adding reuse reference
- Preserves all verification checks from the original skill

## Output
The team assigned based on the first true condition in the ordered evaluation
