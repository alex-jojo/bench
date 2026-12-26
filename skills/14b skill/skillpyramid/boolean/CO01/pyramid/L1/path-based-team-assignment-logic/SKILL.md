---
name: path-based-team-assignment-logic
description: |
  High-level pattern for determining repository team ownership through hierarchical path condition evaluation
---

# Path-Based Team Assignment Logic

## Purpose
Define a reusable evaluation framework for mapping file paths to repository teams based on a strict order of conditions.

## When to Use
When determining team ownership for files in a codebase with a structured directory layout, particularly when paths contain nested directories or specific patterns.

## Inputs / Expected Context
- File path string to evaluate
- Predefined conditions (a-f) with explicit precedence rules

## Workflow
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If false, check if the path starts with `sdk/tests/` (condition b)
3. If false, check for any directory component containing `generated`, `v2`, or `models` at any depth (conditions c/d/e)
4. If false, check if the filename ends with `.py` (condition f)
5. If none apply, use the default team assignment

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
A structured evaluation framework that lower-level skills can implement to determine team ownership based on path characteristics
