---
name: OD-od07-h12
description: |
  **Skill:**
---

**Skill:**  
The promotion is determined by the first true condition among the three. If the customer's order is their first (a), the promotion is "Double points". If not, check if the customer is a member (b) and ordered via app (c), which also triggers "Double points". If not, check if the subtotal is ≥200 (d) and order day is weekend (f), which triggers "Free shipping". Otherwise, no promotion applies.  

**Instance-specific guidance:**  
- **"Double points"** applies if the order is a first order (a) or if the customer is a member (b) and ordered via app (c).  
- **"Free shipping"** applies if the subtotal is ≥200 (d) and the order is on a weekend (f).  
- **"No promotion"** is the default if none of the above conditions are met.  

**Unresolved alternative:**  
The condition involving store-brand items (e) was not used in the current case, but it could still influence promotions in other scenarios. However, the current feedback confirms "Double points" as correct, so no further testing is needed for this instance.  

**Supporting trajectory:**  
H12 (correct feedback confirms "Double points" applies when a is true).
