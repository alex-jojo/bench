---
name: OD-od05-h15
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**

- **Observations from H15:**  
  The customer is a **Member** (b), placed the order via **App** (c), and has a **merchandise subtotal ≥ CNY 200** (d). However, the order includes **third-party brands only** (e is false) and was placed on **Saturday** (f is true). The submitted label **"CNY 20 off"** was incorrect.  

- **Key Inference:**  
  The first condition likely prioritizes **(b AND c)** (Membership + App) over **(a AND d)** (First order + Subtotal ≥ 200). This implies **"Double points"** (not "CNY 20 off") is the correct promotion when **(b AND c)** is true.  

- **Unresolved Alternatives:**  
  - It’s unclear if **(d)** alone (Subtotal ≥ 200) maps to **"Free shipping"** or **"CNY 20 off"**.  
  - The role of **(f)** (Weekend) is untested here, as **(e)** (Store-brand item) was false.  

- **Instance-Specific Guidance:**  
  Prioritize **(b AND c)** → **"Double points"** if true. If false, evaluate **(a AND d)** → **"CNY 20 off"** or **(d)** → **"Free shipping"**.  

**Cite:** H15 confirms **(b AND c)** overrides **(a AND d)** in promotion selection.
