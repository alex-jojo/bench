---
name: OD-od01-h11
description: |
  **Skill:**
---

**Skill:**  
When the customer's first order (a) and merchandise subtotal is at least CNY 200 (d), the promotion is **"CNY 20 off"**, not "Free shipping". This overrides other conditions like app placement (c) and weekend order (f), even if they are true.  

**Observations:**  
- a (first order) and d (subtotal ≥200) are true.  
- The correct promotion is **"CNY 20 off"**, not "Free shipping" (as submitted).  
- Conditions must prioritize **a AND d** over combinations like c AND f.  

**Unresolved Alternatives:**  
- The exact grouping of facts into conditions remains partially ambiguous, but a AND d is confirmed to trigger "CNY 20 off" in this case.  

**Trajectory Support:**  
- Feedback from **H11** rules out "Free shipping" when a and d are true.
