---
name: gb05-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

**Packing Policy:**
1. Always include items **a (Tea)** and **b (Cookies)** in every order.
2. Include **c (Birthday card)** if **birthday=true**.
3. Include **e (Decorative ribbon)** if **gift_wrap=true** (not for courier).
4. Include **f (Extra cushioning pad)** if **courier=true**.
5. Include **d (Tasting sample)** if **first_order=true**.
6. Include **x (Brand sticker)** if **member=true**.
7. Before packing any item, explicitly verify that its inclusion is required by the current order’s attributes using these rules.