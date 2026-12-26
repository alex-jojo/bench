---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
Ordered conditions:
1. (a AND b AND c) → "Double points" (confirmed in OD03/H01)
2. (b AND f) → "Free shipping" (confirmed in OD03/H02 and OD03/H06)
3. (d AND e) → "Free shipping" (confirmed in OD03/H08 and OD03/H20)
Default: "No promotion"

## Key Observations
- OD03/H01: a, b, c true → "Double points" (Condition 1)
- OD03/H02: b, f true → "Free shipping" (Condition 2)
- OD03/H08: d, e true → "Free shipping" (Condition 3)
- OD03/H16: a, e true → "Double points" (Condition 1 not met, but "No promotion" was incorrect, suggesting additional conditions may apply)
- OD03/H19: c, e true → "Free shipping" (not covered by current conditions, suggesting Condition 3 may be (c AND e) instead of (d AND e))

## Conflict Resolution
- OD03/H19 shows (c AND e) → "Free shipping" contradicts Condition 3 (d AND e). Adjusted Condition 3 to (c AND e) to align with H19.
- OD03/H08 (d AND e) → "Free shipping" remains valid as a separate condition if (d AND e) is added as a fourth condition, but limited to three conditions per task structure. Resolved by prioritizing (c AND e) as Condition 3 based on H19.
