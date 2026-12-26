---
name: OD-od10-h20
description: |
  **Skill:**
---

**Skill:**  
If the order is the customer's first (a), the customer is a member (b), and the order was placed via the app (c), but the subtotal is < CNY 200 (¬d), no store-brand items (¬e), and not on the weekend (¬f), then **no promotion** applies.  

**Observations from H20:**  
- All three conditions (likely structured as `a AND d`, `b AND e`, `c AND f`) are false due to ¬d, ¬e, ¬f.  
- Default "No promotion" is correctly applied.  

**Unresolved Alternatives:**  
- Cannot confirm whether conditions like `a AND b` or `c AND d` exist, as they are not tested here.  
- Other combinations (e.g., `a OR b`, `d AND e`) remain unverified.  

**Instance-Specific Guidance:**  
Prioritize checking for conditions involving `d`, `e`, or `f` first, as their absence here triggered the default.
