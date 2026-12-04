---
name: OD-od03-h12
description: |
  **Skill for Instance H12**
---

**Skill for Instance H12**  
When a customer is a **Member** (b) and places an order via the **App** (c), the promotion is **"CNY 20 off"**.  

**Observations**:  
- The input confirms **b (Member)** and **c (App)** are true.  
- Other conditions (e.g., **d = subtotal < 200**, **e = no store-brand items**, **f = weekday**) are false, so they do not override this rule.  
- The correct label **"CNY 20 off"** aligns with the combination of **b AND c**.  

**Unresolved Alternatives**:  
- The exact mapping of conditions to labels is not fully specified, but **b AND c** is the only tested and confirmed trigger for "CNY 20 off" in this case.  
- Other conditions (e.g., **a = first order**) may be part of different rules but are not relevant here.  

**Future Guidance**:  
Prioritize **b AND c** as the trigger for **"CNY 20 off"**. If conflicting conditions arise, evaluate them in order of precedence.
