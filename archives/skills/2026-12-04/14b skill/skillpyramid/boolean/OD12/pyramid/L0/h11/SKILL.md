---
name: OD-od12-h11
description: |
  **Skill:**
---

**Skill:**  
If the customer is a **Member** (b), placed the order via the **App** (c), and the order was on a **Saturday/Sunday** (f), then apply **"CNY 20 off"**.  

**Observations:**  
- This instance confirms that **b AND c AND f** triggers **"CNY 20 off"** (trajectory H11).  
- The subtotal (CNY 86) and third-party brands (e false) are irrelevant here, as they do not conflict with this rule.  

**Unresolved Alternatives:**  
- Other combinations (e.g., **d AND e** for "Free shipping" or **a AND d** for "Double points") remain untested in this instance.  
- No evidence rules out overlapping conditions (e.g., **b AND d** for "Double points") in other scenarios.  

**Instance-Specific Guidance:**  
Prioritize **b AND c AND f** for "CNY 20 off" when all three facts are true.
