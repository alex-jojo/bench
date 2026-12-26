---
name: OD-od03-h15
description: |
  **Skill for Instance H15**
---

**Skill for Instance H15**  
If the customer is a **Member** (b) **AND** the merchandise subtotal is ≥ CNY 200 (d), apply **Free shipping**.  

**Observations from H15**:  
- **b (Member)** and **d (subtotal ≥ 200)** are true → triggers "Free shipping" (confirmed correct).  
- Other facts (e.g., **e** [store-brand item] or **a** [first order]) are irrelevant here, as they belong to other conditions.  

**Unresolved Alternatives**:  
- Could **e** (store-brand item) or **f** (weekend) be part of another condition? Not tested here, but **e** is true in H15 but not used for the correct label.  
- **Default** remains untested unless all conditions fail.  

**Future Guidance**:  
Prioritize checking **b AND d** first for "Free shipping." If false, evaluate other combinations (e.g., **d AND e** for "CNY 20 off" or **c AND f** for "Double points"). Use default only if all conditions fail.  

**Cited Trajectory**: H15 (correctly applied "Free shipping" via b AND d).
