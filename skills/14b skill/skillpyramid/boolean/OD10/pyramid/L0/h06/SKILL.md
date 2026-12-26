---
name: OD-od10-h06
description: |
  **Skill:**
---

**Skill:**  
When a customer is a **Member** (b), places an order via the **App** (c), and has a merchandise subtotal ≥ CNY 200 (d), but the order **does not include a store-brand item** (¬e) and was **not placed on the weekend** (¬f), the conditions for all three promotions fail. This leads to the **default "No promotion"** being applied.  

**Observations from H06:**  
- **b, c, d** are true, but **e, f** are false.  
- No promotion condition is satisfied (e.g., "store-brand + weekend" for free shipping, "app + member" for CNY 20 off, or "subtotal ≥ 200" for double points).  
- **Unresolved alternatives:** The exact structure of the three conditions is unknown, but this case confirms that **b ∧ c ∧ d** alone is insufficient to trigger a promotion without additional factors (e.g., e or f).  

**Future Guidance:**  
Check if any of the three conditions explicitly require **e** or **f** to be true. If not, "No promotion" is valid for this configuration.
