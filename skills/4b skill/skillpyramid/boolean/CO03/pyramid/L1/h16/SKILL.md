---
name: CO-co03-h16
description: |
  Assigns team label based on file path structure, delegating to shared payments module logic for standardized processing
---

# File Path Team Assignment

## Purpose
Determines the correct team ownership for files based on directory structure, delegating to shared payments logic for standardized processing

## When to Use
- When file paths contain the 'generated' directory component
- For files in the sdk/src/... directory structure
- When payment-related logic needs standardized handling

## Inputs / Expected Context
- File paths containing 'generated' directory
- SDK source directory structure
- Payment-related file extensions (ts, py, etc.)

## Workflow
1. Check if file path contains 'generated' directory component
2. [reuse skill: payments-module-logic | when: contains 'generated' | provides: payments module logic]
3. Apply standardized payment processing logic
4. Delegate to payment-specific handlers when needed
5. Ensure consistent team assignment for payments module files

## Verification
- Confirm team assignment is @example/payments for paths matching condition c
- Validate that generated/v2/models overrides are handled correctly
- Check that payment-specific logic is consistently applied

## Constraints / Guardrails
- Only applies to files in sdk/src/... directory
- Overrides are handled through condition priority (a > c/d/e)
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized team assignment with delegation to payments-module-logic for files containing 'generated' directory
