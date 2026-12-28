---
name: CO-co03-h04
description: |
  Determines team ownership for files in sdk/src/payments/ directory by reusing shared payment module logic
---

# CO-co03-h04: Payments Module Team Assignment

## Purpose
Identifies the correct team ownership (`@example/payments`) for files in the sdk/src/payments/ directory by delegating to a shared payment module logic skill.

## When to Use
- Files in sdk/src/payments/ directory
- When payment module logic needs to be applied
- For files that match condition a (payments directory) and do not override with generated/v2/models

## Inputs / Expected Context
- File paths under sdk/src/payments/
- Payment-related file extensions (ts, py, etc.)
- Directory structure containing payments module components

## Workflow
1. Identify file path starting with sdk/src/payments/
2. Verify directory structure for payments module components
3. [reuse skill: payments-module-logic | when: sdk/src/payments/... | provides: payments module logic]
4. Delegate to payment-specific handlers when needed
5. Rely on reused skill to ensure consistent team assignment

## Verification
- Confirm team assignment is @example/payments for paths matching condition a
- Validate that generated/v2/models overrides are handled correctly
- Check that payment-specific logic is consistently applied via the reused skill

## Constraints / Guardrails
- Only applies to files in sdk/src/payments/ directory
- Overrides are handled through condition priority (a > c/d/e)
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized payment module logic implementation with team assignment @example/payments for matching paths
