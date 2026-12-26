---
name: OD-od06-h19
description: |
  **Skill:**
---

**Skill:**  
If the customer is a first-time order (a) and a member (b), apply **"Double points"**. This condition takes precedence over others. The submitted "CNY 20 off" was incorrect because the true condition (a AND b) maps to "Double points", not "CNY 20 off".  

**Observations:**  
- In H19, a (first order) and b (member) are true, triggering the first condition.  
- The other facts (c, e, f) are false, and d (subtotal ≥200) is true but irrelevant here.  
- The default ("No promotion") is not used.  

**Unresolved Alternatives:**  
- The exact mapping of conditions to labels (e.g., which condition uses d) remains unclear, but a AND b → "Double points" is confirmed.  
- Other conditions (e.g., d → "Free shipping") or combinations may exist but are not tested here.  

**Instance-Specific Guidance:**  
Prioritize checking a AND b first. If true, apply "Double points" regardless of other facts.
