---
name: co-co03-h04
description: |
  Specific case for payments module with Python files
---

# Payments Module Python File Ownership Rule

## Purpose
Delegate to ordered-path-evaluation when file path starts with `sdk/src/payments/` and ends with `.py` to determine team ownership.

## When to Use
When evaluating file paths that:
- Start with `sdk/src/payments/`
- End with `.py`
- Require team assignment based on structured condition evaluation

## Inputs / Expected Context
- File path matching `sdk/src/payments/**.py`
- Access to ordered-path-evaluation skill for condition evaluation

## Workflow
[reuse skill: ordered-path-evaluation | when: file path starts with sdk/src/payments/ and ends with .py | provides: team ownership determination]

## Verification
- Confirm path matches `sdk/src/payments/**.py` pattern
- Validate that ordered-path-evaluation correctly applies condition a first
- Ensure no overriding conditions (like v2/models) are erroneously applied

## Constraints / Guardrails
- Only applies to Python files in payments module
- Relies on ordered-path-evaluation's strict evaluation sequence
- Does not handle edge cases outside its specific pattern

## Output
Team label (`@example/payments` or fallback from ordered-path-evaluation) based on condition evaluation
