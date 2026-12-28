---
name: co-co03-h19-revised
description: |
  Determines team assignment for test files based on 'generated' directory, with reuse of payments module logic for overlapping paths in sdk/src/payments/
---

# Test File Team Assignment

## Purpose
Assigns team based on file path structure, with reuse of payments module logic for overlapping paths in sdk/src/payments/

## When to Use
- Files in sdk/tests/... directory
- When 'generated' directory component is present
- For paths that may overlap with payments module logic

## Inputs / Expected Context
- File paths under sdk/tests/
- Presence of 'generated' directory component
- Overlapping paths with sdk/src/payments/ directory

## Workflow
1. Check if path contains 'generated' directory component
2. If present, [reuse skill: payments-module-logic | when: generated directory present | provides: payment module logic] for overlapping paths
3. Assign team based on 'generated' component (default to @example/core if no match)
4. Ensure consistent team assignment for overlapping paths

## Verification
- Confirm team assignment is @example/sdk-tooling for paths with 'generated'
- Validate payments-module-logic is reused for overlapping paths
- Check that team assignment remains consistent for overlapping paths

## Constraints / Guardrails
- Only applies to files in sdk/tests/ directory
- 'generated' component takes precedence over other conditions
- Payments-module-logic is reused only for overlapping paths
- Preserves original team assignment logic for non-overlapping paths

## Output
Team assignment based on 'generated' directory component, with reuse of payments-module-logic for overlapping paths
