---
name: CO-co10-h12
description: |
  Determine @example/payments ownership using immediate payments directory check
---

# Determine Payments Team Ownership

## Purpose
Assign **@example/payments** team label when file paths start with `sdk/src/payments/` or `sdk/tests/payments/`, delegating to a shared validation skill.

## When to Use
Use when evaluating file paths in the SDK source or test directories for team ownership determination.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: evaluating SDK path | provides: immediate payments directory check]
2. If the shared skill returns **@example/payments**, assign that team label
3. Otherwise, follow default evaluation rules for other directory patterns

## Verification
- Confirm the shared skill correctly identifies paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Validate that deeper components like `v2` or `models` are ignored per shared skill constraints
- Ensure no other conditions override the shared skill's decision

## Constraints / Guardrails
- Only applies to paths directly under `sdk/src/` or `sdk/tests/`
- Relies entirely on shared validation skill for core logic
- Follows the same precedence rules as the shared skill

## Output
Team label **@example/payments** if condition is met, otherwise pass to next evaluation step
