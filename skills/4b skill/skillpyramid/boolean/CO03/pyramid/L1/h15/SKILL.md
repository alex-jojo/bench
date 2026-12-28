---
name: CO-co03-h15
description: |
  Determines team for test files, with reuse of payments-module-logic for payments-related test contexts
---

# Test File Team Assignment

## Purpose
Assigns teams to test files based on directory structure, with reuse of payments-module-logic for payments-related test contexts.

## When to Use
- Files in sdk/tests/ directory
- When test file path matches payments-related context (e.g., sdk/tests/payments/...)
- For test files that do not override conditions like generated/v2/models

## Inputs / Expected Context
- File paths under sdk/tests/
- Test-related file extensions (ts, py, etc.)
- Directory structure containing test contexts (e.g., payments, orders)

## Workflow
1. Identify file path starting with sdk/tests/
2. Check if path contains payments-related context (e.g., sdk/tests/payments/...)
3. [reuse skill: payments-module-logic | when: path contains payments/ | provides: payments module logic]
4. If payments context is present, delegate to payments-module-logic
5. Else, apply standardized test team logic
6. Delegate to test-specific handlers when needed
7. Ensure consistent team assignment for test files

## Verification
- Confirm team assignment is @example/quality for paths matching condition b
- Validate that payments-related test files reuse payments-module-logic
- Check that test-specific logic is consistently applied
- Ensure no conflicts with payments-module-logic for test files

## Constraints / Guardrails
- Only applies to files in sdk/tests/ directory
- Payments-related context must be explicitly in path
- Payments-module-logic is reused only for payments-related test files
- Preserves original test context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized test file team assignment with reuse of payments-module-logic for payments-related test contexts
