---
name: OD-od01-h06
description: |
  **Skill for Instance H06:**
---

**Skill for Instance H06:**

- **Observations:**  
  - `a` is false (prior orders = 2).  
  - `b` is false (membership = "Regular customer").  
  - `c` is false (order channel = "Website").  
  - `d` is false (subtotal = CNY 86 < 200).  
  - `e` is false (brands = "Third-party only").  
  - `f` is false (order day = Wednesday).  

- **Conclusion:** All six facts are false. No condition can be satisfied, so the **default** ("No promotion") applies.  

- **Unresolved Alternatives:**  
  - The exact conditions for "Free shipping" are not explicitly stated in the task definition, but the submission of "Free shipping" was incorrect. Future cases must prioritize verifying fact validity before assuming promotion eligibility.  

- **Guidance:** Always evaluate the three conditions in order, using only the facts that are explicitly true. If none apply, default to "No promotion." Avoid assumptions about untested promotion rules.  

**Trajectory ID:** H06
