---
name: OD-od08-h01
description: |
  **Skill for Instance H01:**
---

**Skill for Instance H01:**

- **Observations:**  
  - `c` (App order) and `e` (store-brand item) are **true**.  
  - `a` (first order) is **false** (prior orders = 2).  
  - `b` (Member) is **false** (status = "Regular customer").  
  - `d` (subtotal ≥ 200 CNY) is **false** (86 CNY).  
  - `f` (weekend order) is **false** (order on Wednesday).  

- **Condition Mapping:**  
  The correct label **"CNY 20 off"** applies to a condition requiring **`c AND e`** (App + store-brand item). This combination is **true** in this case, triggering the promotion.  

- **Unresolved Alternatives:**  
  - Other conditions (e.g., `d` or `f`) are **not tested** here due to their falsity.  
  - No evidence rules out a condition involving `b` (Member status) or `a` (first order), but these facts are **false** in this case.  

**Future Guidance:**  
If an order is placed via the **App** and includes a **store-brand item**, apply **"CNY 20 off"**. Default to **"No promotion"** if none of the conditions are met.
