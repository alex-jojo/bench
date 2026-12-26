---
name: hierarchical-path-team-assignment-framework
description: |
  High-level pattern for determining repository team ownership through hierarchical path condition evaluation
---

# Hierarchical Path Team Assignment Framework

## Purpose
Define a reusable evaluation framework for mapping file paths to repository teams based on a strict order of conditions, allowing lower-level skills to implement specific team mappings.

## When to Use
When determining team ownership for files in a codebase with a structured directory layout, particularly when paths contain nested directories or specific patterns that require condition prioritization.

## Inputs / Expected Context
- File path string to evaluate
- Predefined conditions (a-f) with explicit precedence rules

## Workflow
1. **Condition a**: Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate `payments` subdirectory under `sdk/src/` or `sdk/tests/`)
2. **Condition b**: If a fails, check if the path starts with `sdk/tests/`
3. **Condition c/d/e**: If b fails, check for any directory component containing `generated`, `v2`, or `models` at any depth
4. **Condition f**: If c/d/e fails, check if the filename ends with `.py`
5. **Default**: If none apply, use the default team assignment

## Verification
- Confirm conditions are evaluated in strict order (a > b > c/d/e > f)
- Validate that nested directory components are properly detected for conditions c/d/e
- Ensure default assignment is only used when all conditions fail

## Constraints / Guardrails
- Condition precedence must be strictly maintained
- Directory depth for conditions c/d/e is unlimited
- Default team assignment is only applied when no other conditions match
- No assumptions about team labels should be made at this abstraction level

## Output
A structured evaluation framework that lower-level skills can implement to determine team ownership based on path characteristics, with explicit condition prioritization and fallback logic
