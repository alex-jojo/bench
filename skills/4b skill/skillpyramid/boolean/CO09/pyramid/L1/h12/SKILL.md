---
name: CO-co09-h12
description: |
  Determines team ownership for file paths using the path-based-team-assignment skill
---

# CO-co09-h12: Path-Based Team Assignment

## Purpose
Delegates file path analysis to a shared reusable skill for consistent team assignment.

## When to Use
- When evaluating file paths in SDK test directories
- For paths starting with "sdk/tests/"
- When following the path-based team assignment rules

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/orders/v2/custom/models/test_dispatch.py")

## Workflow
[reuse skill: path-based-team-assignment | when: evaluating file path against conditions a-f | provides: team ownership]

## Verification
- Confirms team assignment matches observed feedback
- Validates condition priority hierarchy (a > b > c > d > e > f)
- Ensures correct handling of directory structure and filename extensions

## Constraints / Guardrails
- Delegates to shared skill for consistent implementation
- Maintains condition evaluation order
- Avoids conflicting team assignments between conditions

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
