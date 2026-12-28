---
name: CO-co03-h13
description: |
  Assigns test files in sdk/tests/payments/... to @example/payments team using shared payment logic
---

# CO-co03-h13

## Purpose
Assigns test files in sdk/tests/payments/... to the @example/payments team using shared payment logic

## When to Use
- Test files in sdk/tests/payments/...
- When payment-related test logic is needed
- For files that do not override conditions like generated/v2/models

## Inputs / Expected Context
- File paths under sdk/tests/payments/
- Test-related file extensions (py, ts, etc.)
- Directory structure containing payments test components

## Workflow
1. Identify file path starting with sdk/tests/payments/
2. Verify directory structure for payments test components
3. [reuse skill: payments-module-logic | when: sdk/tests/payments/... | provides: payments module logic]
4. Delegate to payment-specific test handlers when needed
5. Ensure consistent team assignment for payments test files

## Verification
- Confirm team assignment is @example/payments for paths matching condition a
- Validate that generated/v2/models overrides are handled correctly
- Check that payment-specific test logic is consistently applied

## Constraints / Guardrails
- Only applies to files in sdk/tests/payments/ directory
- Overrides are handled through condition priority (a > c/d/e)
- Preserves original test context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized payment test logic implementation with team assignment @example/payments for matching paths
