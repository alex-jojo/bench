---
name: OD-od10-h01
description: |
  **Skill:**
---

**Skill:**  
When an order is the customer's first (a), placed via the app (c), has a subtotal ≥ CNY 200 (d), and includes a store-brand item (e), but the customer is not a "Member" (b is false) and not placed on a weekend (f is false), **no promotion** applies. This aligns with the default outcome observed in H01.  

**Unresolved Alternatives:**  
- Conditions involving `b` (e.g., "Double points" for members) or `f` (e.g., "Free shipping" for weekend orders) are untested here.  
- The exact structure of the three conditions remains unspecified, but this trajectory confirms that `a`, `c`, `d`, and `e` alone are insufficient to trigger a promotion without `b` or `f`.  

**Instance-Specific Guidance:**  
Focus on `b` and `f` as critical differentiators for promotions. If either is true, re-evaluate the conditions. Otherwise, default to "No promotion."
