---
name: OD-od01-h08
description: |
  **Skill:**
---

**Skill:**  
If the customer is a **Member** (fact `b`), apply **"Double points"**.  

**Observations:**  
- The correct promotion was **"Double points"** for this order.  
- The customer had **membership status "Member"** (fact `b` is true).  
- Other facts (e.g., store-brand item `e`, weekend order `f`) were also true, but the promotion was triggered by the **first true condition**, which must have been **`b`** (since it is the only fact directly linked to "Double points" in this context).  

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., `e AND f`, or `b AND e`) could also trigger "Double points" in other cases.  
- The exact structure of the three conditions remains unspecified, but the evidence **rules out** the default ("No promotion") and promotions tied to false facts (e.g., `a`, `c`, `d`).  

**Instance-Specific Guidance:**  
Prioritize **`b`** (membership status) as the first condition when evaluating promotions. If true, apply **"Double points"** immediately.
