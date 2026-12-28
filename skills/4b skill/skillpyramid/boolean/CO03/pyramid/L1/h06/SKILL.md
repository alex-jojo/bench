---
name: co-co03-h06
description: |
  Assigns team based on 'generated' directory and delegates to payments-module-logic for payment-related logic
---

# Team Assignment for Generated Files

## Purpose
Assigns team based on 'generated' directory and delegates payment-related logic to payments-module-logic

## When to Use
- Files in sdk/src/.../generated/...
- When 'generated' directory is present in the path
- For files that require payment processing logic

## Inputs / Expected Context
- File paths containing 'generated' directory
- Payment-related file extensions (ts, py, etc.)
- Directory structure containing generated module components

## Workflow
1. Identify file path containing 'generated' directory
2. Check for payment module conditions (payments directory)
3. [reuse skill: payments-module-logic | when: path starts with sdk/src/payments/ | provides: payments module logic]
4. Assign team based on 'generated' directory
5. Ensure consistent team assignment for generated files

## Verification
- Confirm team assignment is @example/sdk-tooling for paths with 'generated'
- Validate that payment module logic is correctly delegated
- Check that generated files are correctly assigned to sdk-tooling

## Constraints / Guardrails
- Only applies to files in sdk/src/.../generated/...
- Overrides are handled through condition priority (c > a/d/e)
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized team assignment for generated files with delegated payment module logic
