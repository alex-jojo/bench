---
name: OD-od12-h11
description: |
  **Skill:**
---

**Skill:**  
When the customer is a **Member** and placed the order via the **App**, the promotion is **"CNY 20 off"**, as observed in trajectory H11. This aligns with the condition `(b AND c)` being true. Other combinations (e.g., `a AND f`) may trigger different promotions, but this specific rule is supported by the example.  

**Unresolved Alternatives:**  
- It is unclear whether `a` (first order) or `f` (weekend) are part of other conditions, as they were not tested in this case.  
- The exact ordering of conditions and their labels must be confirmed with additional examples.  

**Instance-Specific Guidance:**  
Prioritize checking if the customer is a **Member** and used the **App** first, as this combination directly maps to **"CNY 20 off"** based on the provided feedback.
