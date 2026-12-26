---
name: OD-od07-h01
description: |
  **Skill:**
---

**Skill:**  
If a customer is a first-time order (a) and a member (b), and the order was placed via the app (c), but the subtotal is under CNY 200 (d false) and no store-brand items (e false), the promotion is **"CNY 20 off"** (condition 2). This applies because condition 1 (d and f) is false (d: 86 < 200, f: Wednesday), and condition 3 (c and e) is false (e: third-party brands). Trajectory H01 confirms this.  

**Unresolved Alternatives:**  
- Could condition 2 be triggered by other fact combinations (e.g., b and c alone)?  
- What if condition 2 uses only b (member) instead of a and b?  

**Instance-Specific Guidance:**  
- Prioritize condition 2 (a AND b) for "CNY 20 off" when d, e, f are false.  
- Ensure all six facts are uniquely assigned across conditions (e.g., condition 1: d AND f; condition 3: c AND e).
