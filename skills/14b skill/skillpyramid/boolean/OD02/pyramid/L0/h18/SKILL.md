---
name: OD-od02-h18
description: |
  **Skill:**
---

**Skill:**  
When an order includes a store-brand item (e) **and** the merchandise subtotal is at least CNY 200 (d), the promotion is **"CNY 20 off"** (Condition 1). This overrides the possibility of "Free shipping" (which may depend on other factors like order channel or day).  

**Observations from H18:**  
- **True facts:** a (first order), d (subtotal ≥ 200), e (store-brand item).  
- **False facts:** b (not "Member"), c (not app), f (not weekend).  
- The submitted label **"Free shipping"** was incorrect because **Condition 1** (e AND d) applies, triggering **"CNY 20 off"** instead.  

**Unresolved Alternatives:**  
- The exact conditions for "Free shipping" are unclear (not tested here).  
- Other combinations of facts (e.g., a AND d) might have been assumed but are ruled out by this instance.  

**Instance-Specific Guidance:**  
Prioritize **Condition 1** (e AND d → "CNY 20 off") when both are true. Avoid assuming "Free shipping" based solely on subtotal (d) or order channel (c).
