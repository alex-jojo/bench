---
name: OD-od10-h10
description: |
  **Skill Induction for Instance H10**
---

**Skill Induction for Instance H10**

**Observations from Trajectory H10:**
- The customer is a **Member** (fact **b** is true), has a **store-brand item** (fact **e** is true), and ordered on a **Saturday** (fact **f** is true). However, the **merchandise subtotal** is **CNY 86** (fact **d** is false), the order was placed via **Website** (fact **c** is false), and the customer has **2 prior completed orders** (fact **a** is false). The submitted label **"No promotion"** was confirmed correct.

**Provisional Skill:**
- **Default applies when:**
  - The **merchandise subtotal is < CNY 200** (fact **d** is false), **even if** the customer is a **Member** (fact **b**), has a **store-brand item** (fact **e**), and orders on a **weekend** (fact **f**).  
  - **Untested possibilities** include whether combinations of **b, e, and f** might trigger a promotion if **d** were true.  
  - **Evidence rules out** promotions requiring **d** (e.g., CNY 200 subtotal thresholds) or **a** (first-order exclusivity) in this case.

**Instance-Specific Guidance:**
- **Prioritize checking** the **merchandise subtotal** (fact **d**) first, as its falsity here **overrides** other true facts (b, e, f).  
- **Unresolved alternatives:** The exact conditions for promotions involving **b, e, and f** remain untested in this instance.  

**Example Skill Statement:**
> If the merchandise subtotal is below CNY 200 (d is false), the default "No promotion" applies **even if** the customer is a Member (b), includes a store-brand item (e), and orders on a weekend (f). This case confirms that **d** is a critical gatekeeper for promotions.
