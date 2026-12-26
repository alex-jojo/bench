---
name: OD-od12-h19
description: |
  **Provisional Skill for Instance H19**
---

**Provisional Skill for Instance H19**  
- **Observations**:  
  - The customer is a **Member** (b = true) and placed the order via the **App** (c = true).  
  - The **merchandise subtotal** is **CNY 86** (d = false), and no **store-brand items** (e = false).  
  - The **submitted label** "Free shipping" was **incorrect**, implying the promotion is not triggered by conditions involving **d**, **e**, or **f**.  

- **Inferred Condition**:  
  The promotion **"CNY 20 off"** applies when **b (Member)** and **c (App)** are true, **not** "Free shipping".  

- **Unresolved Alternatives**:  
  - Other conditions (e.g., **d** or **a**) are untested here but may apply in different cases.  
  - The exact structure of the three ordered conditions remains partially unknown.  

- **Guidance for Future Cases**:  
  Prioritize **b AND c** as a trigger for **"CNY 20 off"**. Avoid assuming **d** or **e** are required for "Free shipping" in similar scenarios.  

**Cited Trajectory**: H19 (incorrect "Free shipping" submission).
