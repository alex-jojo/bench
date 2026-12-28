---
name: CO-co03-h03
description: |
  Determines team assignment for files in sdk/tests/payments/... directory using reuse reference to payments-module-logic
---

# Team Assignment for Test Payments Files

## Purpose
Assigns files in sdk/tests/payments/... to @example/quality while reusing standardized payment module logic from payments-module-logic for overlapping paths.

## When to Use
- Files in sdk/tests/payments/... directory
- When payment testing logic is needed
- For files that may also match payments module conditions

## Inputs / Expected Context
- File paths under sdk/tests/payments/
- Payment-related file extensions (py, ts, etc.)
- Directory structure containing payments module components

## Workflow
1. Identify file path starting with sdk/tests/payments/
2. Verify directory structure for payments module components
3. [reuse skill: payments-module-logic | when: path in sdk/src/payments/... | provides: payments module logic]
4. Apply standardized test logic for payment processing
5. Ensure consistent team assignment for test paths

## Verification
- Confirm team assignment is @example/quality for paths matching condition b
- Validate that payments-module-logic is used for overlapping paths in sdk/src/payments/
- Check that test-specific logic is consistently applied

## Constraints / Guardrails
- Only applies to files in sdk/tests/payments/ directory
- Payments-module-logic is used for overlapping paths in sdk/src/payments/
- Preserves original test context while applying shared logic
- Does not conflict with payments team for sdk/src/payments/ paths

## Output
Standardized test logic implementation with team assignment @example/quality for matching paths
