---
name: CO-co03-h07
description: |
  Determines the correct team for file paths based on directory structure and conditions, with a reuse reference to payments-module-logic for payments module files
---

# File Path Team Assignment

## Purpose
Assigns the correct team to file paths based on directory structure and conditions, with prioritization for payments module logic.

## When to Use
- For file paths in sdk/src/... directory
- When determining team ownership based on directory structure
- For paths that may match multiple conditions

## Inputs / Expected Context
- File path relative to sdk/src/
- Directory structure components
- File extension (if applicable)

## Workflow
1. Check if the directory immediately after `sdk/src/` is exactly `payments`:
   [reuse skill: payments-module-logic | when: directory after sdk/src/ is payments | provides: payments module logic]
2. If not, check if the path starts with `sdk/tests/`:
   [reuse skill: @example/quality | when: path starts with sdk/tests/ | provides: quality team assignment]
3. If not, check if any directory component is exactly `generated`:
   [reuse skill: @example/quality | when: directory contains generated | provides: quality team assignment]
4. If not, check if any directory component is exactly `v2`:
   [reuse skill: @example/quality | when: directory contains v2 | provides: quality team assignment]
5. If not, check if any directory component is exactly `models`:
   [reuse skill: @example/quality | when: directory contains models | provides: quality team assignment]
6. If not, check if the filename ends with `.py`:
   [reuse skill: @example/quality | when: file ends with .py | provides: quality team assignment]
7. Default to @example/quality if none of the above conditions are met

## Verification
- Confirm team assignment is @example/payments for paths matching condition a
- Validate that payments-module-logic is correctly reused for payments directory files
- Check that other conditions are properly evaluated when payments module logic is not applicable

## Constraints / Guardrails
- Only applies to files in sdk/src/... directory
- Payments module logic takes priority over other conditions
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Team assignment based on directory structure and conditions, with payments module logic prioritized
