---
name: od-od12-h11
description: |
  Apply "CNY 20 off" promotion when app placement (c) and weekend (f) conditions are met via sequential evaluation.
---

# Apply CNY 20 off Promotion

## Purpose
Trigger "CNY 20 off" promotion when app placement (c) and weekend (f) conditions are met in evaluation order.

## When to Use
When evaluating promotions for orders placed through the app (fact c) on Saturday/Sunday (fact f).

## Inputs / Expected Context
- Fact c: Order placed through app
- Fact f: Order placed on weekend
- Condition evaluation order: [c AND f, ...other conditions...]

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: c AND f | provides: promotion result]
2. If "CNY 20 off" is returned from condition evaluation, apply the promotion.
3. Otherwise, proceed to evaluate other conditions or use default.

## Verification
Confirm "CNY 20 off" is applied when both c and f are true, and no higher-priority conditions override it.

## Constraints / Guardrails
- Only applies when c AND f are true and no earlier conditions in the sequence are met.
- Requires proper condition ordering in the evaluation sequence.
- Depends on condition-evaluation-in-order skill for sequential condition checking.

## Output
"CNY 20 off" promotion when conditions c and f are met in evaluation order.
