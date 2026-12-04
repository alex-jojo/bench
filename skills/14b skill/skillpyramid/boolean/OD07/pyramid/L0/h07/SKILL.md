---
name: OD-od07-h07
description: |
  **Skill for Instance H07**
---

**Skill for Instance H07**  
- **Observations**: All three conditions (a–c, d–f, etc.) are false due to:  
  - `a = false` (prior orders = 2).  
  - `b = false` ("Regular customer" ≠ "Member").  
  - `c = false` (order channel = "Website" ≠ "App").  
  - `d = false` (subtotal = CNY 86 < 200).  
  - `e = false` ("Third-party brands only" ≠ "store-brand item").  
  - `f = false` (order day = Wednesday).  
- **Conclusion**: When **no facts are true**, the **default** ("No promotion") applies.  
- **Unresolved Alternatives**: The exact structure of the three conditions is unknown, but they must require **at least one fact to be true** to trigger a promotion.  
- **Guidance**: Always verify all facts against the conditions; if none match, default to "No promotion."  

**Supporting Trajectory**: H07 (incorrect submission of "CNY 20 off" when all facts were false).
