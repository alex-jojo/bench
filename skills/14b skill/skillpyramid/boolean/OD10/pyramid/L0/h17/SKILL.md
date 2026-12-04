---
name: OD-od10-h17
description: |
  **Skill:**
---

**Skill:**  
When the customer is a *Member* and placed the order via the *App* (facts **b** and **c** are true), but the merchandise subtotal is below CNY 200 (**d** is false) and no store-brand items are included (**e** is false), the promotion defaults to **"No promotion"**. This overrides the incorrect assumption that **"Double points"** applies here.  

**Observations:**  
- **b** (Member) and **c** (App) are true, but no other facts are met.  
- The submitted **"Double points"** was incorrect, ruling out any condition that would map **b** and **c** to that label.  
- The default **"No promotion"** is triggered because none of the three conditions are satisfied (all require additional facts not present here).  

**Unresolved Alternatives:**  
- The exact conditions for **"Double points"** remain unclear, as this case does not confirm or refute its triggers.  
- Other conditions (e.g., involving **a**, **d**, or **f**) are not active here.  

**Instance-Specific Guidance:**  
If **b** and **c** are true but **d** and **e** are false, always default to **"No promotion"** unless a condition explicitly links **b** and **c** to another label.
