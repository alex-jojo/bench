

Based on the provided examples, the promotion logic appears to prioritize the following conditions in order:

1. **Free shipping** is applied if the merchandise subtotal is ≥ CNY 200 (d) **and** the order includes a store-brand item (e), or if the order is placed on a weekend (f).  
2. **CNY 20 off** is applied if the customer is a first-time order (a) or if the order is placed via the app (c) **and** includes a store-brand item (e).  
3. **Double points** is applied if the customer is a member (b) **and** the order is placed via the app (c).  
4. **No promotion** is the default if none of the above conditions are met.  

### Supporting Trajectory IDs:
- **H03, H06, H14, H19** (Free shipping via d and e/f).  
- **H01, H05, H10, H18** (CNY 20 off via a or c/e).  
- **H13, H16** (No promotion when d/e/f are false).  

### Unresolved Alternatives:
- The exact interaction between store-brand items (e) and weekend orders (f) for Free shipping remains ambiguous in some cases (e.g., H03).  
- The role of membership (b) in triggering Double points is not fully validated due to conflicting feedback in H02 and H07.  

**Skill:**  
Evaluate promotions in this order:  
1. If **d (subtotal ≥200)** and **e (store-brand)** or **f (weekend)** → **Free shipping**.  
2. Else if **a (first order)** or **c (app) and e (store-brand)** → **CNY 20 off**.  
3. Else if **b (member) and c (app)** → **Double points**.  
4. Else → **No promotion**.  

This structure aligns with the majority of correct labels in the examples, though edge cases may require further refinement.