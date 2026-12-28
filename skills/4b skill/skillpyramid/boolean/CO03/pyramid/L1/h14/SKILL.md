---
name: CO-co03-h14
description: |
  Determines team assignment for payment module files by delegating to shared payment logic skill
---

# Team Assignment for Payment Module Files

## Purpose
Delegates team determination for payment module files to a shared logic skill, ensuring consistent team assignment for sdk/src/payments directory files.

## When to Use
- Files in sdk/src/payments/... directory
- When payment module logic needs to be determined
- For files that do not override conditions like generated/v2/models

## Inputs / Expected Context
- File paths under sdk/src/payments/
- Payment-related file extensions (ts, py, etc.)
- Directory structure containing payments module components

## Workflow
1. Identify file path starting with sdk/src/payments/
2. [reuse skill: payments-module-logic | when: path starts with sdk/src/payments/ | provides: payments module logic]
3. Verify team assignment is @example/payments for paths matching condition a
4. Handle overrides through condition priority (a > c/d/e)
5. Ensure consistent team assignment for payments module files

## Verification
- Confirm team assignment is @example/payments for paths matching condition a
- Validate that generated/v2/models overrides are handled correctly
- Check that payment-specific logic is consistently applied

## Constraints / Guardrails
- Only applies to files in sdk/src/payments/ directory
- Overrides are handled through condition priority (a > c/d/e)
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized team assignment for payment module files using shared logic skill
