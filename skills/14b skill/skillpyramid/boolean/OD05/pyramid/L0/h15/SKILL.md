---
name: OD-od05-h15
description: |
  **Skill for Instance H15**
---

**Skill for Instance H15**  
When a customer has zero prior orders (a), is a "Member" (b), and placed the order via the app (c), **"Double points"** applies first, overriding other conditions like weekend orders (f) or subtotal thresholds (d).  

**Evidence**:  
- Trajectory H15 confirms a = true, b = true, c = true.  
- These facts satisfy a condition mapping to "Double points" (higher priority than f or d).  
- The submitted "CNY 20 off" (linked to f) was incorrect because the earlier condition (a ∧ b ∧ c) was met.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is not fully known, but the evidence rules out "CNY 20 off" as the first-applied promotion in this scenario.  
- Other conditions (e.g., d or f) may still apply if a, b, and c are false.  

**Future Guidance**:  
Prioritize checking for (a ∧ b ∧ c) first, as this combination likely triggers "Double points" regardless of other factors.
