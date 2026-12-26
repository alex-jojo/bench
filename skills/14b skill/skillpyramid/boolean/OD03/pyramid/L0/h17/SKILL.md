---
name: OD-od03-h17
description: |
  **Skill for Instance H17:**
---

**Skill for Instance H17:**

- **Observations:**  
  - `a` (first order) is **true**.  
  - `d` (subtotal ≥ CNY 200) is **true**.  
  - `f` (weekend order) is **true**.  
  - `b` (Member), `c` (app), and `e` (store-brand item) are **false**.  

- **Untested Possibility:**  
  The promotion "Free shipping" might require a combination of facts not met here (e.g., `e` or `c`).  

- **Evidence Rules Out:**  
  The submission "Free shipping" is incorrect because the conditions for that promotion likely involve unmet facts (e.g., store-brand items or app usage).  

- **Provisional Skill:**  
  If a customer has their **first order** (`a`), spends **≥ CNY 200** (`d`), and orders on a **weekend** (`f`), the promotion is **not "Free shipping"**. Prioritize conditions involving `a`, `d`, and `f` for alternatives like **"CNY 20 off"** or **"Double points"**.  

- **Unresolved Alternatives:**  
  The exact mapping of conditions to promotions for `a`, `d`, and `f` remains ambiguous. Test if these facts align with "CNY 20 off" or "Double points" in future cases.  

**Trajectory IDs:** H17.
