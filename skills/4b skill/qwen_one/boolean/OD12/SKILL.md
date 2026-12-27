

The promotions are applied based on the following conditions, evaluated in order:

1. **If the order includes a store-brand item (e) or is placed on Saturday/Sunday (f)** → **Double points**.  
2. **If the subtotal is ≥ CNY 200 (d) and the order was placed via the app (c)** → **CNY 20 off**.  
3. **If the customer is a first-time order (a) and a member (b)** → **Free shipping**.  
4. **Default: No promotion**.  

### Key Observations:
- **Double points** apply when either a store-brand item is included or the order is on the weekend.  
- **CNY 20 off** is triggered by a high subtotal (≥ 200 CNY) and app placement.  
- **Free shipping** is reserved for first-time members using the app.  
- **No promotion** is the fallback when none of the above conditions are met.  

### Example Cases:
- **H17**: Includes a store-brand item (e) and is placed on Saturday (f) → **Double points**.  
- **H15**: Placed on Saturday (f) → **Free shipping** (condition 3).  
- **H02**: First-time member (a, b), app (c), subtotal < 200 → **CNY 20 off** (condition 2).  
- **H12**: Includes a store-brand item (e) but no weekend → **No promotion** (default).  

### Unresolved Ambiguity:
- **H15** (Saturday, no store-brand item) is correctly assigned **Free shipping** under condition 3, but **H13** (store-brand item + weekend) is incorrectly labeled **CNY 20 off** instead of **Double points**, suggesting a possible overlap in condition prioritization.  

**Skill**: The store applies promotions based on a priority of store-brand items or weekend orders, followed by app-based discounts for high subtotals, and finally free shipping for first-time members.