---
name: OD-od07-h13
description: |
  **Skill:**
---

**Skill:**  
When the customer is a **Member** (fact b), the promotion **"Double points"** applies, regardless of other factors. This is supported by trajectory H13, where the submission of "No promotion" was incorrect despite the membership status being "Member."  

**Unresolved alternatives:**  
- The exact conditions for "Double points" (e.g., whether it requires additional facts like order day or channel) are not fully confirmed.  
- Other conditions (e.g., involving fact f: Saturday) might also apply but were not tested here.  

**Instance-specific guidance:**  
Prioritize fact **b (Member)** as a trigger for "Double points" unless contradicted by explicit conditions. If multiple conditions apply, use the first true one in the ordered list.
