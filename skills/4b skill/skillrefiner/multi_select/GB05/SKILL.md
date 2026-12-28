---
name: gb05-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- c: if birthday is true
- e: if courier is true or gift_wrap is true
- a: if first_order is true
- b: if first_order is true
- d: if first_order is true
- f: if courier and gift_wrap are true
- x: if member is true
- y: if courier is true

## Key Observations
- GB05/R05: c is included when birthday is false, contradicting the rule. However, this case is negative and confirms that c is required only when birthday is true.
- GB05/R13: d is included when first_order is true and gift_wrap is false, indicating d is required when first_order is true, not just gift_wrap.
- GB05/R10: x is included when member is true, confirming its requirement.
- GB05/R18: y is included when courier is true, confirming its requirement.
