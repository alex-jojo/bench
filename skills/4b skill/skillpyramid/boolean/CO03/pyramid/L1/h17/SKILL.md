---
name: CO-co03-h17
description: |
  Determines team assignment for test files using shared payment logic and file metadata
---

# Test File Team Assignment

## Purpose
Identifies the correct team for test files based on directory structure and file extension, with delegation to payment logic when applicable.

## When to Use
- Files in sdk/tests/... directory
- When determining team assignment for test files
- For files that match payment module patterns

## Inputs / Expected Context
- File paths under sdk/tests/
- Test file extensions (py, ts, etc.)
- Directory structure containing test components

## Workflow
1. Analyze file path for payment module conditions (a, b, c, d, e, f)
2. Check if file is in a "models" directory (condition e) and has .py extension (condition f)
3. [reuse skill: payments-module-logic | when: models directory and .py file | provides: payments module logic]
4. Apply team assignment based on condition priority (a > c/d/e > default)
5. Ensure consistent team assignment for test files matching payment patterns

## Verification
- Confirm team assignment is @example/payments for paths matching payment conditions
- Validate that generated/v2/models overrides are handled correctly
- Check that payment-specific logic is consistently applied

## Constraints / Guardrails
- Only applies to files in sdk/tests/ directory
- Overrides are handled through condition priority (a > c/d/e)
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Team assignment based on file path analysis, with delegated payment logic for matching patterns
