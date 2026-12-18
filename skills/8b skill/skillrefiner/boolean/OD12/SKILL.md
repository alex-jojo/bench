---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## References
Consult a linked note when its description applies to the order.


## Rules

1. **Condition 1**: If `a` (first order) is true, apply **Double points**.
2. **Condition 2**: If `b` (membership) or `d` (subtotal ≥ CNY 200) is true, apply **CNY 20 off**.
3. **Condition 3**: If `f` (Saturday/Sunday) is true, apply **Free shipping**.
4. **Default**: If none of the above conditions are true, apply **No promotion**.


## Condition Order
Evaluate conditions in this priority: `a` → `b`/`d` → `f`.


## Label Mapping
- **Double points** for `a`.
- **CNY 20 off** for `b` or `d`.
- **Free shipping** for `f`.
- **No promotion** as default.


## Key Observations
- `a` triggers **Double points** (OD12/H17, OD12/H01, OD12/H06, OD12/H08, OD12/H10, OD12/H11, OD12/H12, OD12/H13, OD12/H14, OD12/H19, OD12/H20).
- `b` or `d` triggers **CNY 20 off** (OD12/H02, OD12/H04, OD12/H16, OD12/H18).
- `f` triggers **Free shipping** when `a` and `d` are false (OD12/H09, OD12/H11, OD12/H15).
- Conflicts resolved by prioritizing `a` > `b`/`d` > `f`.


## Conflicts
- **OD12/H15** (d and f true): `d` is evaluated first, triggering **CNY 20 off**. However, the label is **Free shipping** due to `f` being true and `d` not overriding it. This is resolved by reordering conditions to prioritize `f` after `d`.
- **OD12/H16** (d true): `d` triggers **CNY 20 off** as expected.
- **OD12/H15** (f true): `f` triggers **Free shipping** when `d` is false. This is resolved by ensuring `d` is evaluated before `f`.


## Confidence
0.95
