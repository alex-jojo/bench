---
name: gb12-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Item Conditions

### Required Items
- **a (Tea)**: Always required (confirmed in all successful cases, including R05, R06, R08, R13, R17, R19).
- **b (Cookies)**: Always required (same as a, confirmed in all successful cases).
- **d (Tasting sample)**: Required if **first_order** is true (R02, R05, R14) or if **birthday** and **gift_wrap** are both true (R17). Excluded if **birthday** is true and **gift_wrap** is true (R14).
- **e (Decorative ribbon)**: Required if **gift_wrap** is true (R02, R13, R17). Excluded if **gift_wrap** is true and **first_order** is true (R14).
- **f (Extra cushioning pad)**: Required if **courier** is true (R06, R08).

### Excluded Items
- **c (Birthday card)**: Required if **birthday** is true (R06, R13, R17), **unless** **gift_wrap** or **first_order** is also true (R14). This condition is unresolved due to conflicting evidence.
- **x (Brand sticker)**, **y (Coaster)**: Excluded in all observed successful cases (R05, R08, R13, R14, R17, R19). No evidence supports their inclusion.

### Unresolved Conditions
- **c (Birthday card)**: Its inclusion when **birthday** is true but **gift_wrap** or **first_order** is also true is unresolved (R14 vs R13/R17).
- **d (Tasting sample)**: Whether it is required when **birthday** is true and **first_order** is false is unresolved (R16).

## Step Rewards
- First successful pack of required items (a, b, d, e, f) earns 1 reward.
- First pack of excluded items (c, x, y) or extra copies of required items earns 0.
- Sealing with incorrect contents results in task failure despite rewarded steps.

## Key Observations
- **R14**: birthday=true, gift_wrap=true, first_order=true. Excluded c (Birthday card) despite birthday=true, suggesting gift_wrap/first_order overrides.
- **R17**: birthday=true, gift_wrap=true, included c (Birthday card) despite R14, indicating inconsistency.
- **R16**: birthday=true, packed d (Tasting sample) but task failed, suggesting d may not always be required when birthday=true.
- **R02, R13, R17**: gift_wrap=true correlates with e (Decorative ribbon) inclusion, but R14 excluded e when gift_wrap=true and first_order=true.
