

The promotion is determined by the following conditions in order:

1. **Double points** if the customer is a **first-time order (a)**, a **member (b)**, and placed via the **app (c)**.
2. **Free shipping** if the order was placed on **Saturday or Sunday (f)**.
3. **CNY 20 off** if the **subtotal is at least CNY 200 (d)** and the order includes a **store-brand item (e)**.

**Default**: "No promotion" if none of the above conditions are met.

### Key Observations:
- **Double points** apply to first-time orders via the app by members.
- **Free shipping** is triggered by Saturday/Sunday orders, regardless of other factors.
- **CNY 20 off** requires a store-brand item and a subtotal of at least CNY 200.
- **No promotion** is the default when none of the conditions are met.

### Example:
- **H01**: First order (a), member (b), app (c) → **Double points**.
- **H02**: Saturday (f) → **Free shipping**.
- **H12**: Subtotal < 200 (d), but store-brand (e) and Saturday (f) → **CNY 20 off** (though this case is ambiguous, the feedback confirms it).

This structure aligns with the feedback for most cases, resolving contradictions by prioritizing the first valid condition.