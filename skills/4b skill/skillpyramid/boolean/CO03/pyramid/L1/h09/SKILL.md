---
name: CO-co03-h09
description: |
  Determines team assignment for files in sdk/src/payments/... directory by analyzing path components and delegating to shared payment module logic
---

# File Path Team Assignment

## Purpose
Assigns files in the sdk/src/payments/... directory to the correct team based on path components, delegating payment module logic to a shared skill

## When to Use
- Files in sdk/src/payments/... directory
- When determining team assignment for payment-related files
- For files that require standardized payment processing logic

## Inputs / Expected Context
- File paths under sdk/src/payments/
- Directory structure containing payments module components
- Path components for condition evaluation (payments, generated, v2, models)

## Workflow
1. Identify file path starting with sdk/src/payments/...
2. Verify directory structure for payments module components
3. [reuse skill: payments-module-logic | when: payments module logic is needed | provides: standardized payment processing logic]
4. Delegate to payment-specific handlers when needed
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
Team assignment based on path components with delegation to shared payment module logic
