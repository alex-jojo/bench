---
name: co-co01-h02
description: |
  Assigns team ownership based on directory components with priority to payments paths
---

# File Ownership Determination

## Purpose
Assigns team ownership based on directory components, with explicit priority to payments paths over other conditions like generated, v2, or models directories.

## When to Use
- When determining team ownership for file paths
- When paths may contain directory components like generated, v2, or models

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override this rule

## Workflow
1. [reuse skill: determine-payments-ownership | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: payments team ownership]
2. If payments team is determined, return @example/payments
3. If no payments match, check if any directory component is generated, v2, or models
4. If found, return @example/core
5. If no match, defer to default team logic

## Verification
- Confirm paths like sdk/src/payments/v2/models/file.py return @example/payments
- Ensure paths like sdk/src/orders/payments/file.py (incorrect structure) are not matched
- Verify paths with generated, v2, or models directories return @example/core

## Constraints / Guardrails
- Payments paths take precedence over generated, v2, or models directories
- Only valid for paths within sdk/ directory structure
- Explicitly overrides conditions c/d/e even if generated, v2, or models directories exist
- Does not apply to paths starting with sdk/tests/ without the payments directory

## Output
- @example/payments for valid payments paths
- @example/core for paths containing generated, v2, or models directories
- Delegates to default team logic for unmatched paths
