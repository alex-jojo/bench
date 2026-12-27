

### Skill: Promotion Determination Based on Order Facts

**Conditions Evaluated in Order:**

1. **Member (b = true):**  
   - If the customer is a member, apply **"CNY 20 off"**.  
   - *This is the highest priority condition and overrides other checks if true.*

2. **First Order (a = true):**  
   - If the order is the customer's first order, apply **"Double points"**.  
   - *This condition is checked only if the first condition (b) is false.*

3. **App Order (c = true) and Subtotal ≥ CNY 200 (d = true):**  
   - If the order is placed via the app and the subtotal meets the threshold, apply **"CNY 20 off"**.  
   - *This condition is checked only if the first two conditions are false.*

4. **Weekend Order (f = true):**  
   - If the order is placed on Saturday or Sunday, apply **"Free shipping"**.  
   - *This condition is checked only if the first three conditions are false.*

5. **Store-Brand Item (e = true):**  
   - If the order includes a store-brand item, apply **"CNY 20 off"**.  
   - *This condition is checked only if the first four conditions are false.*

6. **Default:**  
   - If none of the above conditions are met, apply **"No promotion"**.

---

**Instance-Specific Guidance:**

- **Prioritize membership (b)** first. If true, "CNY 20 off" applies regardless of other facts.  
- **Check first-order status (a)** if b is false.  
- **Check app (c) and subtotal (d)** if a is false.  
- **Check weekend (f)** if the first three conditions are false.  
- **Check store-brand item (e)** if the first four conditions are false.  
- **Default to "No promotion"** if all conditions fail.  

---

**Unresolved Alternatives:**

- If the order meets **c (app)** and **d (subtotal ≥ 200)** but not **b (member)**, the promotion could be "CNY 20 off" or "Double points" depending on condition ordering.  
- If the order meets **f (weekend)** and **e (store-brand item)**, the promotion could be "Free shipping" or "CNY 20 off" based on condition priority.  
- The interaction between **a (first order)** and **b (member)** may vary in some cases, but "Double points" is the default for a true first order.  

---

**Label Mapping:**  
- **"CNY 20 off"**: Member (b), store-brand item (e), app + subtotal (c & d), weekend (f).  
- **"Double points"**: First order (a).  
- **"Free shipping"**: Weekend (f).  
- **"No promotion"**: All conditions false.