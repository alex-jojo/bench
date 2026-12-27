

The store applies promotions based on the following conditions, evaluated in order:

1. **First order (a):** If the customer has no prior orders, the promotion is **CNY 20 off**.  
2. **Member and app order (b and c):** If the customer is a member and placed the order via the app, the promotion is **Double points**.  
3. **Subtotal ≥ 200, store-brand item, and weekend (d, e, f):** If the subtotal is ≥ 200, the item is a store-brand, and the order is placed on Saturday/Sunday, the promotion is **Free shipping**.  
4. **Default:** If none of the above conditions are met, the promotion is **No promotion**.  

### Key Observations:
- **CNY 20 off** is applied for first orders (a) or when the subtotal is ≥ 200 and the item is store-brand (d and e), regardless of the day.  
- **Double points** are applied for members who order via the app (b and c).  
- **Free shipping** is applied for high-value store-brand orders on weekends (d, e, f).  
- **No promotion** is the fallback for all other cases.  

### Example Inferences:
- **H02 (a true):** First order → **CNY 20 off** (correct).  
- **H04 (b true, c false):** Member but no app → check next condition (d, e, f) → **Double points** (correct).  
- **H01 (a false, d and e true):** First condition fails, but d and e are true → **CNY 20 off** (incorrect submission, but correct promotion).  

This structure aligns with the feedback, resolving conflicts by prioritizing the first applicable condition.