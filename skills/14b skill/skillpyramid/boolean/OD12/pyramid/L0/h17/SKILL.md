---
name: OD-od12-h17
description: |
  **Skill for Instance H17**
---

**Skill for Instance H17**  
If the customer's first order (a) is true, apply **"Double points"** promotion.  

**Observations**:  
- In H17, **a** (first order) was true, and the correct promotion was "Double points".  
- The three conditions must include **a** as the first evaluated condition, as it triggered the label.  
- Other conditions (e.g., **c** and **d** for "CNY 20 off" or **e** and **f** for "Free shipping") were not evaluated due to the early match on **a**.  

**Unresolved Alternatives**:  
- The exact order of the three conditions (e.g., whether **a** was first) is inferred from the feedback. Other condition orders (e.g., **c** and **d** first) are not ruled out but are inconsistent with the correct label here.  
- No evidence yet confirms whether **a** is the only condition for "Double points" or if other combinations (e.g., **a** and **b**) could also apply.  

**Future Guidance**:  
Prioritize checking **a** (first order) first when evaluating promotions. If true, apply "Double points" immediately.
