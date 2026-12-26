---
name: OD-od04-h01
description: |
  **Skill for Instance H01**
---

**Skill for Instance H01**  
If the customer is a first-time order (a), a Member (b), and placed the order via the app (c), then **"Double points"** applies. This overrides the default "No promotion" even if other conditions (e.g., subtotal < CNY 200 or non-weekend order) are false.  

**Observations:**  
- Trajectory H01 confirms **a, b, c** are true, triggering "Double points".  
- The submitted "No promotion" was incorrect because the first condition (a AND b AND c) is met.  

**Unresolved Alternatives:**  
- The exact structure of the three conditions is not fully known, but this instance rules out any condition relying on **d** (subtotal ≥ CNY 200) or **f** (weekend).  
- Future cases must prioritize checking **a, b, c** first if they align with "Double points".
