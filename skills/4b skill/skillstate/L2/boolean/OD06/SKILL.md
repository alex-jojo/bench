

**Decision Policy:**

1. **If (d or e) is true**: Apply **"Free shipping"**.  
   - **Condition**: Merchandise subtotal ≥ CNY 200 (d) **or** order includes a store-brand item (e).  
   - **Used facts**: d, e.  

2. **If (f or c) is true**: Apply **"CNY 20 off"**.  
   - **Condition**: Order placed on Saturday/Sunday (f) **or** ordered through the app (c).  
   - **Used facts**: f, c.  

3. **If (a or b) is true**: Apply **"Double points"**.  
   - **Condition**: Customer is a first-time order (a) **or** a member (b).  
   - **Used facts**: a, b.  

4. **Default**: Apply **"No promotion"** if none of the above conditions are met.  

---

**Explanation:**  
- This policy ensures each of the six public facts (a, b, c, d, e, f) is used exactly once across the three conditions.  
- The first condition prioritizes "Free shipping" for orders with a high subtotal or store-brand items, aligning with the correct label in bucket OD06-006.  
- The second condition prioritizes "CNY 20 off" for weekend orders or app orders, resolving conflicts in the training data.  
- The third condition prioritizes "Double points" for first-time customers or members, matching the correct label in bucket OD06-005.  
- The default "No promotion" applies only when none of the conditions are met, ensuring consistency with the feedback in bucket OD06-007.  

**Uncertainty:**  
- The policy assumes that "Free shipping" (condition 1) takes precedence over "Double points" (condition 3), even if both conditions are true. This is supported by the feedback in bucket OD06-001, where "Free shipping" was the correct label despite the customer being a member (b) and ordering a store-brand item (e).  
- The use of "a or b" in condition 3 ensures the "Double points" label is applied for first-time orders or members, resolving the example in bucket OD06-005.