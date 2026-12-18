---
name: OD-od07-h01
description: |
  **Skill:**
---

**Skill:**  
When the customer is a member (b) and the order includes a store-brand item (e), or the customer is a member (b) alone, the promotion applied is **"CNY 20 off"**. This is supported by the example where the customer was a member (b) and the order included third-party brands (e was false), yet the condition (b OR e) was met, triggering the label.  

**Unresolved Alternative:**  
The example's conditions might involve a different combination (e.g., (b AND d) or (c AND f)), but the evidence rules out these possibilities since the correct label was "CNY 20 off" when b was true. Future cases must verify if (b OR e) is the consistent trigger for this promotion.  

**Guidance:**  
Prioritize checking membership status (b) and store-brand items (e) as the second condition in the ordered conditions. If either is true, apply "CNY 20 off". If not, evaluate other conditions.
