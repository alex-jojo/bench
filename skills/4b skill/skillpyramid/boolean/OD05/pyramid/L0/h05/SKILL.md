---
name: OD-od05-h05
description: |
  The example shows that when the order meets **d (subtotal ≥ CNY 200)** and **f (Saturday)**, the promotion is **\"Free shipping\"**. This is the first true condition in the ordered checks. The other conditions (a and b, e and c) are evaluated only if the prior conditions are false. The correct promotion is determined by the first true condition in the sequence: **d and f → \"Free shipping\"**.
---

The example shows that when the order meets **d (subtotal ≥ CNY 200)** and **f (Saturday)**, the promotion is **"Free shipping"**. This is the first true condition in the ordered checks. The other conditions (a and b, e and c) are evaluated only if the prior conditions are false. The correct promotion is determined by the first true condition in the sequence: **d and f → "Free shipping"**.  

**Skill:**  
If the order meets **d (subtotal ≥ CNY 200)** and **f (Saturday)**, apply **"Free shipping"**. If not, check the next condition (a and b → "Double points") or (e and c → "CNY 20 off"). If none apply, use **"No promotion"**.  

**Unresolved Alternative:**  
The order could also meet **a (first order)** and **b (member)**, but since **d and f** are checked first, they override the second condition. This suggests the conditions are prioritized in the order: **d and f → a and b → e and c**.
