---
name: CO-co03-h08
description: |
  Determines team assignment for files in sdk/src/payments/ directory by reusing shared payment module logic
---

# File Path Team Assignment

## Purpose
Identifies the correct team for files in the sdk/src/payments/ directory by delegating to a shared payment module logic skill

## When to Use
- Files in sdk/src/payments/ directory
- When determining team assignment for payment-related files
- For paths that match condition a (payments directory) regardless of subdirectories

## Inputs / Expected Context
- File paths under sdk/src/payments/
- Directory structure containing payments module components
- Payment-related file extensions (ts, py, etc.)

## Workflow
1. Identify file path starting with sdk/src/payments/
2. [reuse skill: payments-module-logic | when: file in sdk/src/payments/ | provides: payments module logic]
3. Delegate team assignment to shared payment module logic
4. Apply standardized payment processing logic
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
Standardized team assignment for payments module files with reuse of shared payment logic
