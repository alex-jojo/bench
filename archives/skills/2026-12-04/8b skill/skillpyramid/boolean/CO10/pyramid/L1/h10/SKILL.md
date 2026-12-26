---
name: CO-co10-h10
description: |
  Determines team ownership for test files using the shared path-team-assignment skill
---

# Test File Team Assignment

## Purpose
Assigns team ownership to test files using the shared path pattern evaluation logic

## When to Use
- When determining ownership for files in `sdk/tests/` directories
- When paths contain `generated`, `v2`, or `models` directories
- When files have `.py` extensions in test directories

## Inputs / Expected Context
- File path string
- Team ownership rules from path-team-assignment

## Workflow
[reuse skill: path-team-assignment | when: path starts with sdk/tests/ | provides: priority-based team assignment]

## Verification
- Confirm `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` returns @example/quality
- Validate `sdk/tests/models/test_utils.py` returns @example/sdk-tooling
- Ensure `sdk/tests/test_helper.py` returns @example/quality

## Constraints / Guardrails
- Relies on the shared path-team-assignment skill for condition evaluation
- Maintains the a > b > c/d/e priority order
- Only applies to paths starting with `sdk/tests/`

## Output
- Team label: @example/quality (for test files) or delegated to path-team-assignment
