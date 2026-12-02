

Based on the analysis of historical submissions, the promotion logic can be inferred as follows:

### **Skill:**
Evaluate conditions in order:
1. **If the customer is a member (b) and placed via app (c)** → **CNY 20 off**.
2. **If the order is on Saturday/Sunday (f) and subtotal ≥200 (d)** → **CNY 20 off**.
3. **If the order is via app (c) and subtotal ≥200 (d)** → **Free shipping**.
4. **If the order includes a store-brand item (e) and is on Saturday/Sunday (f)** → **Double points**.
5. **Default**: **No promotion**.

### **Unresolved Alternatives:**
- **H06** (regular customer, app, subtotal ≥200, Wednesday) falls into condition 3 (app + subtotal ≥200), but feedback indicates it should not be "CNY 20 off". This suggests a possible overlap or exception in the rules not captured by the current logic.
- **H19** (app, subtotal ≥200, Wednesday) matches condition 3, but feedback indicates it should not be "Free shipping", indicating potential additional constraints (e.g., membership status or product type).

### **Instance-Specific Guidance:**
- **CNY 20 off** is prioritized for members placing orders via app or on weekends with ≥200 subtotal.
- **Free shipping** applies to app orders with ≥200 subtotal, excluding cases where other promotions (e.g., store-brand items on weekends) override it.
- **Double points** is reserved for store-brand items on weekends, but exceptions exist (e.g., H03).