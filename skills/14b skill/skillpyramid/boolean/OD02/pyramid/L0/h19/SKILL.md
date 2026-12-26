---
name: OD-od02-h19
description: |
  **Skill:**
---

**Skill:**  
When a customer is a first-time order (a), a member (b), and placed the order via the app (c), the promotion is **"Double points"**. This combination (a AND b AND c) triggers the first condition, overriding other possibilities.  

**Observations from H19:**  
- **True:** a (prior orders = 0), b (Member), c (App).  
- **False:** d (subtotal < 200), e (no store-brand items), f (not weekend).  

**Unresolved Alternatives:**  
- The exact conditions for "CNY 20 off" or "Free shipping" are not confirmed here.  
- No evidence rules out that other conditions (e.g., d AND e) might apply in different scenarios.  

**Instance-Specific Guidance:**  
Prioritize the **a AND b AND c** condition for "Double points" when all three facts are true. Avoid assuming "CNY 20 off" unless d (subtotal ≥ 200) is explicitly met.  

**Cited Trajectory:** H19 (incorrect submission of "CNY 20 off" despite a, b, c being true).
