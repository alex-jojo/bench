---
name: gb07-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence.

## Policy Rules

1. **Core Items**: Always include items **a (Tea)** and **b (Cookies)** in every order.
2. **Conditional Additions**:
   - Include **c (Birthday card)** *if and only if* `birthday=true`.
   - Include **e (Decorative ribbon)** *if* `gift_wrap=true`.
   - Include **f (Extra cushioning pad)** *if* `courier=true`.
3. **Exclusions**:
   - **Never** include items **d (Tasting sample)**, **y (Coaster)**, or **x (Brand sticker)** unless explicitly required by attributes (which they are not).
   - **Never** include **c (Birthday card)** when `birthday=false`.
4. **Validation**: Before packing any item, cross-check its required status against the current order attributes using the policy rules. Only pack items confirmed as required by the policy.

## Procedure

Read the current task, apply the policy rules above, and use the available tools to finish.