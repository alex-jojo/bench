---
name: OD-od07-h13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the customer is a **Member** (b) **and** the order was placed on a **Saturday/Sunday** (f), then a promotion applies (e.g., "Double points"). This overrides the default "No promotion" in such cases.  

**Observations from H13:**  
- **b (Member)** and **f (Saturday)** are true, but the submitted "No promotion" was incorrect.  
- **Unresolved alternatives:** The exact promotion (e.g., "Double points" vs. "CNY 20 off") depends on the condition's mapping, which is not fully specified here.  
- **Evidence rules out:** Conditions relying on false facts (e.g., app channel [c], subtotal ≥200 [d], store-brand item [e]).  

**Future Guidance:**  
Check for **b AND f** first. If true, apply the associated promotion (not "No promotion").
