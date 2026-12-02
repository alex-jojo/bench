---
name: OD-od01-h03
description: |
  **Skill:**
---

**Skill:**  
When an order is placed via the app (c) and the merchandise subtotal is at least CNY 200 (d), the promotion applied is **"Free shipping"**. This condition takes precedence over others, as it is evaluated first. The submission of **"CNY 20 off"** was incorrect because the first applicable condition (app + subtotal ≥ 200) triggered **"Free shipping"** instead.  

**Observations:**  
- All six facts (a, b, c, d, e, f) are true in this case.  
- The correct promotion is determined by the first condition that evaluates to true.  
- The conditions likely prioritize **(c AND d)** → "Free shipping" over **(e AND f)** → "CNY 20 off" or **(a AND b)** → "Double points".  

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether "Double points" or "Free shipping" is prioritized) is not fully determined, but "Free shipping" is confirmed as the correct label here.  
- The default ("No promotion") is not applicable, as all conditions are true.  

**Instance-Specific Guidance:**  
- For future cases where **(c AND d)** is true, apply **"Free shipping"** immediately, as this condition is evaluated first.  
- If **"CNY 20 off"** is submitted, verify whether **(e AND f)** is the first true condition (unlikely in this case).
