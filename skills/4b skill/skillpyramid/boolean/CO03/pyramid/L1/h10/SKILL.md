---
name: CO-co03-h10
description: |
  Determines team assignment for files in sdk/tests/... based on directory structure and overrides
---

# Team Assignment for Test Files

## Purpose
Identifies the correct team for files in the sdk/tests/ directory by evaluating directory structure and overriding conditions.

## When to Use
- Files in sdk/tests/...
- When determining team assignment for test files
- For paths that may override default team assignments

## Inputs / Expected Context
- File paths under sdk/tests/
- Directory structure containing tests, payments, generated, models, etc.
- File extensions (py, ts, etc.)

## Workflow
1. Check if the path starts with sdk/tests/ (condition b)
2. If condition b is true, evaluate directory components for overrides:
   - If directory contains 'generated' (condition c), use @example/quality
   - If directory contains 'models' (condition e), use @example/core
   - If none of the overrides apply, use default @example/core
3. [reuse skill: payments-module-logic | when: path starts with sdk/src/payments/ | provides: payments module logic]

## Verification
- Confirm team assignment matches conditions a (payments), c (generated), e (models), or default
- Validate that generated/models overrides are handled correctly
- Ensure payments-module-logic is only used for sdk/src/payments/ files

## Constraints / Guardrails
- Only applies to files in sdk/tests/ directory
- Overrides are handled through condition priority (a > c/d/e)
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Team assignment based on file path structure and overrides, with payments module logic for sdk/src/payments/ files
