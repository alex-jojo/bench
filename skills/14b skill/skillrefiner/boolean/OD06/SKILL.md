---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Rules
- **Condition 1**: If a (first order) AND d (subtotal ≥ CNY 200) are true, apply **Free shipping**.
- **Condition 2**: If c (app channel) AND e (store-brand item) are true, apply **Free shipping**.
- **Condition 3**: If b (Member) OR f (weekend order) is true, apply **CNY 20 off**.
- **Default**: Apply **No promotion** if none of the above conditions are met.

## Key Observations
- **H01, H03, H12, H17**: a AND d → Free shipping (confirmed correct).
- **H01, H20**: c AND e → Free shipping (confirmed correct).
- **H06**: a, b, f → Double points (conflicts with Condition 3, which would trigger CNY 20 off; unresolved).
- **H07**: c AND d → Free shipping (not explicitly covered by current conditions, but confirmed correct; unresolved).
- **H15**: e is true, but CNY 20 off was incorrect (suggests e triggers Free shipping or Double points, not CNY 20 off).
- **H14**: e is true, but No promotion was incorrect (confirms e triggers a promotion, likely Free shipping).

## Notes
- Conflicts in H06 and H07 suggest Condition 3 (b OR f → CNY 20 off) may need reevaluation.
- e (store-brand item) appears to trigger Free shipping or Double points, but not CNY 20 off.
- Default is only used when no conditions apply (e.g., H04, H08, H09).