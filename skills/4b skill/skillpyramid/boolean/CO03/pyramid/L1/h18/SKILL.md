---
name: CO-co03-h18
description: |
  Processes files in the sdk/src/orders directory, delegating payment-related logic to the payments-module-logic skill when applicable
---

# Order Module Logic

## Purpose
Provides reusable capabilities for processing order-related files in the sdk/src/orders directory, delegating payment logic to the payments-module-logic skill when applicable.

## When to Use
- Files in sdk/src/orders/... directory
- When order processing logic is needed
- For files that do not override conditions like generated/v2/models

## Inputs / Expected Context
- File paths under sdk/src/orders/
- Order-related file extensions (py, ts, etc.)
- Directory structure containing order module components

## Workflow
1. Identify file path starting with sdk/src/orders/
2. Check if the path contains a payments module component (e.g., payments/v2/generated)
3. [reuse skill: payments-module-logic | when: payments module component detected | provides: payments module logic]
4. If no payments module component is detected, verify directory structure for order module components
5. Apply standardized order processing logic
6. Delegate to order-specific handlers when needed
7. Ensure consistent team assignment for order module files

## Verification
- Confirm team assignment is @example/core for paths matching condition e
- Validate that payments module logic is delegated correctly when applicable
- Check that order-specific logic is consistently applied

## Constraints / Guardrails
- Only applies to files in sdk/src/orders/ directory
- Payments module logic is delegated when the path contains payments/v2/generated components
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized order module logic implementation with team assignment @example/core for matching paths
