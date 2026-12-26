---
name: OD-od03-h08
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: condition-evaluation-framework | when: a OR b, c OR d, e OR f | provides: promotion label]

**Evidence:**  
- The order's subtotal (218 CNY) satisfies **d**, making the second condition (c OR d) true, leading to "Free shipping".  
- The customer is a "Regular customer" (so **b** is false), and the order was placed via **Website** (so **c** is false).  
- The three conditions are: **a OR b**, **c OR d**, **e OR f**. The first true condition (**c OR d**) triggers "Free shipping".  

**Unresolved Alternative:**  
If **d** were false but **c** were true, "Free shipping" would still apply. However, the example confirms **d** alone suffices.  

**Instance-Specific Guidance:**  
Check **d** (subtotal ≥200) first. If true, apply "Free shipping". If **d** is false, check **c** (app order). If neither is true, proceed to the next condition.  

**Label:** "Free shipping"
