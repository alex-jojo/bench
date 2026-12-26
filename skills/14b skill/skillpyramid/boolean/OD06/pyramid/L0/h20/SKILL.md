---
name: OD-od06-h20
description: |
  **Skill for Instance H20**
---

**Skill for Instance H20**  
If the order was placed via the app **and** includes a store-brand item, then **"Free shipping"** applies.  

**Observations:**  
- **c (App)** and **e (store-brand item)** are both true in this case.  
- The submitted label **"Free shipping"** was confirmed correct, indicating this combination triggers that promotion.  

**Unresolved Alternatives:**  
- Other conditions (e.g., involving subtotal, membership, or order day) are not tested here.  
- The exact logic for other labels (e.g., "Double points" or "CNY 20 off") remains unspecified.  

**Instance-Specific Guidance:**  
Prioritize checking for **c AND e** first in future cases, as this combination directly maps to **"Free shipping"** in this instance.
