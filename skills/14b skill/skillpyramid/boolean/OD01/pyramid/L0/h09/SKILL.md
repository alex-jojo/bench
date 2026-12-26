---
name: OD-od01-h09
description: |
  **Skill Induction for Instance H09**
---

**Skill Induction for Instance H09**  
- **Observations**:  
  - The order is the customer's first (a), they are a "Member" (b), placed via app (c), includes a store-brand item (e), and was placed on Saturday (f).  
  - Merchandise subtotal is **< CNY 200** (d is false).  
- **Confirmed Conditions**:  
  - At least one of the three conditions must be true (since "No promotion" is incorrect).  
  - The **most likely true condition** is **a AND b** (first order + member), which would trigger **"Double points"**.  
  - Alternatively, **e AND f** (store-brand + weekend) could trigger **"Free shipping"**.  
- **Unresolved Ambiguity**:  
  - The exact condition structure is unknown, but the presence of **a, b, e, f** rules out "CNY 20 off" (requires d).  
  - The correct promotion is either **"Double points"** or **"Free shipping"**, depending on the priority of conditions.  
- **Instance-Specific Guidance**:  
  - If the first condition checks **a AND b**, label **"Double points"**.  
  - If the first condition checks **e AND f**, label **"Free shipping"**.  
  - Avoid defaulting to "No promotion" when **a, b, e, f** are all true.  

**Provisional Skill**:  
> If the order is a first-time member's (a) and they are a "Member" (b), apply **"Double points"**. If the order includes a store-brand item (e) and was placed on Saturday/Sunday (f), apply **"Free shipping"**. Do not default to "No promotion" when these facts are present.
