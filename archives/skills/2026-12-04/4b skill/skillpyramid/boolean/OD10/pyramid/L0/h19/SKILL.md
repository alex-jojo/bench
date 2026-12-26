---
name: OD-od10-h19
description: |
  The customer's order meets fact **a** (first order) but not any other facts (b-f are false). The three conditions and default must use all six facts exactly once. The first true condition is **a**, which implies the promotion is tied to **a**. Since the submitted label \"Free shipping\" was incorrect, the correct promotion must correspond to **a**.
---

The customer's order meets fact **a** (first order) but not any other facts (b-f are false). The three conditions and default must use all six facts exactly once. The first true condition is **a**, which implies the promotion is tied to **a**. Since the submitted label "Free shipping" was incorrect, the correct promotion must correspond to **a**. 

**Skill:**  
If the customer's first order (fact **a**) is true, the promotion is **"Double points"**. Other conditions (b-f) are false, so the first true condition determines the label.  

**Unresolved Alternative:**  
The promotion for **a** could be "No promotion" if conditions are structured differently, but the feedback rules out "Free shipping", aligning with "Double points" as the correct label.  

**Instance-Specific Guidance:**  
Check **a** first. If true, "Double points" is the promotion. Feedback confirms "Free shipping" is wrong, so prioritize "Double points" when **a** is true.
