---
name: OD-od07-h14
description: |
  **Skill for Instance H14**
---

**Skill for Instance H14**  
When an order includes a store-brand item (e) and was placed on a weekend (f), but has a merchandise subtotal < CNY 200 (¬d), is placed via Website (¬c), and the customer is a "Regular customer" (¬b), the promotion is **not** "Double points" (as submitted).  

**Observations:**  
- e (store-brand) and f (weekend) are true, but other facts (¬a, ¬b, ¬c, ¬d) rule out most conditions.  
- The submitted "Double points" was incorrect, implying that the promotion here is either the default or another option (e.g., "No promotion").  

**Unresolved Alternatives:**  
- The three conditions may involve combinations like (e AND f) → "CNY 20 off" or (e OR f) → "Free shipping", but this remains untested.  
- The default promotion (e.g., "No promotion") may apply when none of the three conditions are met.  

**Guidance:**  
For future cases with e and f true but ¬d, ¬c, ¬b, prioritize the default unless explicit conditions involving e/f are confirmed.
