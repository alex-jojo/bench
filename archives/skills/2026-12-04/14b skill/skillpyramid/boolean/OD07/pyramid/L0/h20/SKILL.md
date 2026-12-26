---
name: OD-od07-h20
description: |
  **Skill:**
---

**Skill:**  
If the order is placed via the app **AND** the merchandise subtotal is ≥ CNY 200, apply **Free shipping**.  

**Observations:**  
- In observation **H20**, the order was placed via the app (`c = true`) and the subtotal was CNY 218 (`d = true`). The submitted label "Double points" was incorrect, confirming that the promotion triggered by `c AND d` is **Free shipping**, not "Double points".  
- This rules out the hypothesis that `a AND b` (first order + membership) triggers "Double points" in this instance.  

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether `c AND d` is checked before `a AND b`) remains unknown. However, the feedback confirms that `c AND d` takes precedence here.  
- Other combinations (e.g., `e OR f`) are not triggered in this case.  

**Instance-Specific Guidance:**  
Prioritize checking `c AND d` (app + subtotal ≥ 200) before evaluating `a AND b` (first order + membership). If `c AND d` is true, apply **Free shipping**.
