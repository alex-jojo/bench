---
name: OD-od12-h09
description: |
  **Skill for Instance H09:**
---

**Skill for Instance H09:**
- **Observations:**  
  - Membership status is "Member" (b = true).  
  - Order placed on Saturday (f = true).  
  - Prior orders exist (a = false).  
  - Order channel is Website (c = false).  
  - Subtotal < CNY 200 (d = false).  
  - No store-brand items (e = false).  

- **Condition Evaluation:**  
  The first true condition is **b AND f** (Member + weekend order), which maps to **"Double points"**.  

- **Unresolved Alternatives:**  
  Other conditions (e.g., d AND e, c AND a) are false, so they are excluded. The default ("No promotion") is also excluded.  

- **Instance-Specific Guidance:**  
  For future cases where **b = true** and **f = true**, apply **"Double points"**. Do not assume the default unless all conditions fail.  

**Cited Trajectory ID:** H09 (incorrect submission of "No promotion" despite valid b + f condition).
