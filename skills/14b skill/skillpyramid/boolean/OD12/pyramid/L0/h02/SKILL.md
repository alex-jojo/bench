---
name: OD-od12-h02
description: |
  **Skill for Instance H02:**
---

**Skill for Instance H02:**  
If the customer is a **Member** and placed the order via the **App**, apply **"CNY 20 off"**.  

**Observations:**  
- **Trajectory H02** confirms that when `membership_status = "Member"` and `order_channel = "App"` (facts **b** and **c**), the promotion is **"CNY 20 off"**.  
- Other facts (e.g., `prior_completed_orders = 0` (a), `merchandise_subtotal < 200` (d), etc.) are irrelevant here because the first applicable condition (b ∧ c) takes precedence.  

**Unresolved Alternatives:**  
- The order of conditions is critical. If **a** (first order) were checked before **b ∧ c**, the promotion might have been **"Double points"** instead. However, **H02** rules this out by confirming **"CNY 20 off"** as correct.  
- No evidence yet links **a** (first order) to **"Double points"** or other promotions.  

**Future Guidance:**  
Prioritize checking **b ∧ c** (Member + App) first for **"CNY 20 off"**, unless overridden by higher-priority conditions.
