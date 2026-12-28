---
name: co-co03-h05
description: |
  Determines team assignment for files in sdk/tests/ directories with models directories by delegating to payments-module-logic
---

# Team Assignment for Test Models

## Purpose
Delegates team assignment determination for files in sdk/tests/... directories containing models directories to the payments-module-logic skill.

## When to Use
- Files in sdk/tests/... directories
- When models directory is present
- For files that require payment-related team assignment logic

## Inputs / Expected Context
- File paths under sdk/tests/...
- Presence of models directory
- Directory structure containing test models

## Workflow
1. Identify file path starting with sdk/tests/...
2. Check for presence of models directory
3. [reuse skill: payments-module-logic | when: models directory present | provides: payment team assignment logic]
4. Apply standardized payment processing logic when applicable
5. Ensure consistent team assignment for payment-related test files

## Verification
- Confirm team assignment is @example/payments for paths matching condition a
- Validate that generated/v2/models overrides are handled correctly
- Check that payment-specific logic is consistently applied

## Constraints / Guardrails
- Only applies to files in sdk/tests/... directories
- Overrides are handled through condition priority (a > c/d/e)
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized team assignment logic for payment-related test files with reuse reference to payments-module-logic
