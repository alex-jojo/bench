---
name: gb04-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence to determine item inclusion.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Item Conditions

- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Required when `birthday` is true **and** `gift_wrap` is true.
- **d (Tasting sample)**: Required when `first_order` is true **and** `gift_wrap` is false.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true. **Unresolved**: Conflicting evidence in R17 suggests additional conditions may apply.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true. **Unresolved**: R10 shows inclusion without reward, indicating potential exceptions.
- **x (Brand sticker)**: Required when `member` is true. **Unresolved**: R13 shows inclusion without reward, suggesting conditional requirements.
- **y (Coaster)**: Not required under any observed conditions.

## Conflicts and Resolutions

- **c (Birthday card)**: R16 (birthday=true, gift_wrap=false) excludes c, confirming `gift_wrap` is a necessary condition alongside `birthday`.
- **d (Tasting sample)**: R10 (gift_wrap=true, first_order=true) includes d but task fails, suggesting `gift_wrap=false` is required for d.
- **e (Ribbon)**: R17 (gift_wrap=true) excludes e, conflicting with R04/R05/R14. No conclusive condition identified.
- **f (Cushioning pad)**: R10 (gift_wrap=true) excludes f, conflicting with R05/R17/R20. No conclusive condition identified.

## Actions

Use `pack(item)` for required items and `seal()` when the box contains exactly one unit of every required item and no others.

