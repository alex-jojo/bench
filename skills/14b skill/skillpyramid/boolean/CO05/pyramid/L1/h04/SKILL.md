---
name: CO-co05-h04
description: |
  Delegates team assignment for paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to hierarchical path evaluation logic.
---

# Payments Directory Team Assignment

## Purpose
Assign `@example/payments` team label to file paths that start with `sdk/src/payments/` or `sdk/tests/payments/`, overriding other conditions through hierarchical path evaluation.

## When to Use
When evaluating paths that explicitly begin with `sdk/src/payments/` or `sdk/tests/payments/`, regardless of deeper directory structures like `generated`, `v2`, or `models`.

## Inputs / Expected Context
- File path string (e.g., `sdk/tests/payments/v1/generated/models/test_refund.py`)
- Access to the `hierarchical-path-evaluation` skill for prioritized condition checking

## Workflow
1. [reuse skill: hierarchical-path-evaluation | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: `@example/payments` team assignment]

## Verification
- Confirm the path starts with `sdk/src/payments/` or `sdk/tests/payments/` before any other conditions are evaluated
- Validate that deeper directories (`generated`, `v2`, `models`) do not affect the outcome

## Constraints / Guardrails
- Only applies to paths explicitly starting with payments directories
- Must not conflict with higher-priority conditions in `hierarchical-path-evaluation`
- Avoid assuming test file attributes override payments directory rules

## Output
Team label `@example/payments` for paths matching the payments directory condition
