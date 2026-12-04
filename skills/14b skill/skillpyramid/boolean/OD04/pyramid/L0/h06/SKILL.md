---
name: OD-od04-h06
description: |
  **Skill:**
---

**Skill:**  
If the customer's first order (a is true), apply "Double points" regardless of other factors. This is supported by trajectory H06, where `prior_completed_orders = 0` (a = true) triggered "Double points" despite false membership status (b), non-app channel (c), and low subtotal (d). Unresolved: Whether other conditions (e.g., store-brand items or weekend orders) could also trigger "Double points" in different scenarios.  

**Instance-specific guidance:**  
Prioritize condition `a` (first order) as the primary trigger for "Double points". Alternative explanations (e.g., store-brand items or weekend orders) remain untested in this case.
