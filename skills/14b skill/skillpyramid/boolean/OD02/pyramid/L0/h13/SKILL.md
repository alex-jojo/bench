---
name: OD-od02-h13
description: |
  **Skill for Instance H13:**
---

**Skill for Instance H13:**

- **Observations:**  
  - The order was placed via **App** (c) and on a **Saturday** (f).  
  - The merchandise subtotal is **≥ CNY 200** (d), but **no store-brand item** is included (e = false).  
  - The customer is a **Member** (b) with **zero prior orders** (a).  

- **Condition Analysis:**  
  - **Condition 1:** Likely `a AND b` (first order + member) → "Double points" (untested here).  
  - **Condition 2:** Likely `d AND e` (subtotal ≥200 + store-brand) → "CNY 20 off" (e is false, so this condition fails).  
  - **Condition 3:** Likely `c AND f` (App + weekend) → "Free shipping" (both true, so this applies).  

- **Conclusion:**  
  The correct promotion is **"Free shipping"** (Condition 3). The user’s submission of "CNY 20 off" was incorrect because **Condition 2** (d AND e) is invalid (e is false).  

- **Unresolved Alternative:**  
  If the promotion rules prioritize `d` (subtotal ≥200) over `c AND f`, the answer might differ, but this case confirms `c AND f` takes precedence when valid.  

**Guidance for Future Cases:**  
Check for **App + weekend** (c AND f) first, as it applies here. Avoid assuming "CNY 20 off" unless both `d` and `e` are true.
