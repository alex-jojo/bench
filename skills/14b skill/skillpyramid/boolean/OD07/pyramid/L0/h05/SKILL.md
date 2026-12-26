---
name: OD-od07-h05
description: |
  **Provisional Skill for Instance H05**
---

**Provisional Skill for Instance H05**  
If the customer is not a first-time order (a = false), is not a "Member" (b = false), and does not meet any of the following:  
- **Condition 1:** First-time order (a = true)  
- **Condition 2:** Member + store-brand item (b = true AND e = true)  
- **Condition 3:** App + subtotal ≥ CNY200 + weekend order (c = true AND d = true AND f = true),  
then **"No promotion"** applies by default.  

**Observations from H05:**  
- a = false (prior orders = 2), b = false ("Regular customer"), c = true, d = true, e = true, f = false (Wednesday).  
- None of the three conditions (a, b∧e, c∧d∧f) are true, so the default "No promotion" is correct.  

**Unresolved Alternatives:**  
- Other promotions (e.g., "CNY 20 off" or "Free shipping") may apply if different conditions (e.g., c∧d without f) are used, but this case does not test those.  
- The exact mapping of conditions to promotions (e.g., which condition corresponds to which label) remains unspecified.  

**Instance-Specific Guidance:**  
Focus on the three conditions:  
1. First-time order (a).  
2. Member + store-brand item (b∧e).  
3. App + subtotal ≥ CNY200 + weekend (c∧d∧f).  
If none are met, apply "No promotion."
