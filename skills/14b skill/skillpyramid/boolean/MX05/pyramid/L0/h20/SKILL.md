---
name: MX-mx05-h20
description: |
  **Skill:**
---

**Skill:**  
When an email contains all three facts **a (service failure)**, **b (customer's business affected)**, and **c (no workaround)**, it must be prioritized as **P0**. This combination directly triggers the highest urgency under the policy, regardless of other factors like executive sender status or urgent requests.  

**Observations from H20:**  
- The email explicitly confirms **a**, **b**, and **c** (service failure, business impact, no workaround).  
- The submitted **P2** was incorrect, confirming that the presence of **a ∧ b ∧ c** overrides other conditions.  

**Unresolved Alternatives:**  
- The role of **e (executive sender)** and **f (urgent request)** in lower-priority scenarios remains untested here but may influence secondary conditions.  

**Guidance:**  
Always check for the **a ∧ b ∧ c** trio first. If true, assign **P0** immediately. Do not defer to other conditions (e.g., **f** or **e**) in such cases.
