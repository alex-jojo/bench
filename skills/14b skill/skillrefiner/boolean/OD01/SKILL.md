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

### Ordered Conditions
1. **(b AND c)** → *Double points* (Member + App order)
2. **(e AND f)** → *CNY 20 off* (Store-brand item + Weekend)
3. **(d)** → *CNY 20 off* (Subtotal ≥ CNY 200)

### Default
*No promotion* if none of the above conditions are met.

### Key Observations
- **OD01/H01**: (b AND c) = true → *Double points* (not CNY 20 off, as feedback ruled it out)
- **OD01/H02**: (e AND f) = true → *CNY 20 off* (correct label)
- **OD01/H03**: (b AND c) = true → *Double points* (not CNY 20 off, as feedback ruled it out)
- **OD01/H07**: (a AND b) = true but (b AND c) = false → fallback to (e AND f) = true → *CNY 20 off* (confirms promotion applies)
- **OD01/H12**: (c AND d) = true but (e AND f) = false → (d) = true → *CNY 20 off* (conflicts with feedback, but (c AND d) not explicitly tested)
- **OD01/H17**: (b AND d) = true → (d) = true → *CNY 20 off* (correct label)
- **OD01/H20**: (a AND b) = true → *Double points* (correct label)

### Conflict Resolution
- **OD01/H12** shows (c AND d) may trigger *Free shipping* in some contexts, but no explicit rule supports this. Cluster 103 suggests (c AND d) → *CNY 20 off*, which aligns with most evidence. Discrepancies are unresolved but localized.
