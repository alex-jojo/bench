---
name: OD-od08-h12
description: |
  **Skill:**
---

**Skill:**  
If an order includes a store-brand item (e) **and/or** was placed on a weekend (f), the promotion is **Free shipping**. This overrides other conditions.  

**Observations from H12:**  
- e (store-brand item) = **True**  
- f (weekend order) = **True**  
- a (first order) = **False** (prior orders = 2)  
- b (membership = "Member") = **False** (status = "Regular customer")  
- c (app channel) = **False** (channel = "Website")  
- d (subtotal ≥ CNY 200) = **False** (subtotal = CNY 86)  

**Conclusion:**  
Conditions involving **e OR f** (e.g., "e OR f → Free shipping") would apply here, making **"Free shipping"** the correct label. The submitted **"Double points"** was incorrect.  

**Unresolved Alternatives:**  
- The exact logical structure of the three conditions is unknown, but **e/f** are strong indicators of **Free shipping**.  
- Other conditions (e.g., involving a, b, c, d) are ruled out by the facts.
