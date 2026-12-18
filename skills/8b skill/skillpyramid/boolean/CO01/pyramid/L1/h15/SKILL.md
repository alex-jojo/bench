---
name: co-co01-h15
description: |
  Handles team ownership determination with priority to payments module paths, delegating to shared logic for sdk/src/payments/ or sdk/tests/payments/ prefixes while handling edge cases like models directories
---

# CO-co01-h15: Payments Ownership Resolution

## Purpose
Determines team ownership for paths with payments module context, delegating to shared logic for sdk/src/payments/ or sdk/tests/payments/ prefixes while handling edge cases like models directories

## When to Use
- Paths containing 'models' directory (condition e)
- Paths not matching the payments module prefix (condition a)
- Paths requiring special handling beyond standard rules

## Inputs / Expected Context
- File path string
- Context about directory structure and conditions

## Workflow
1. [reuse skill: determine-payments-ownership | when: payments module prefix | provides: payments team ownership]
   - If result is @example/payments, return immediately
2. Check if path contains 'models' directory (condition e)
3. If 'models' directory is present, return @example/core
4. If no matching conditions, defer to default team logic

## Verification
- Confirm paths like sdk/src/payments/v2/models/file.py use shared logic
- Ensure paths like sdk/src/orders/payments/file.py are not matched
- Validate 'models' directories correctly default to core team

## Constraints / Guardrails
- Only applies to paths not matching payments module prefix
- 'models' directory takes precedence over other conditions
- Does not override explicit payments module prefixes

## Output
- @example/payments for valid payments module paths
- @example/core for paths containing 'models' directory
- Delegates to default logic for unmatched paths
