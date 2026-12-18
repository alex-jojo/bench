---
name: OD-od06-h12
description: |
  **Skill for Instance H12:**
---

**Skill for Instance H12:**  
The observation confirms that when the merchandise subtotal is at least CNY 200 (fact **d**), the promotion **"Free shipping"** applies. However, the order of conditions determines which rule is prioritized. While **d** is explicitly tied to "Free shipping" in this case, other conditions (e.g., **e** for store-brand items) could override it if checked earlier. The example rules out "Double points" and "CNY 20 off" as the correct labels, but does not test scenarios where **e** or **a** (prior orders) might trigger alternative promotions. Future cases should verify whether **d** consistently maps to "Free shipping" or if condition ordering introduces variability.  

**Guidance:**  
- **Fact d (subtotal ≥200)** is strongly linked to "Free shipping" in this instance.  
- **Unresolved:** The interaction between **d** and other conditions (e.g., **e**) remains untested. If **e** were checked first, it might trigger a different promotion.  
- **Instance-specific:** The example’s correct label ("Free shipping") aligns with **d** being the first true condition, but other orders with overlapping facts could yield different outcomes.
