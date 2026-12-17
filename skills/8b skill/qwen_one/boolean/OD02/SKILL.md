

**Skill for Promotion Selection:**

- **Priority Conditions (Evaluated in Order):**
  1. **(e AND d)** → **CNY 20 off** (Store-brand item + subtotal ≥ CNY 200)
  2. **(f AND c)** → **Free shipping** (Saturday/Sunday + app order)
  3. **(a AND b)** → **Double points** (First-time order + member)

- **Default:** **No promotion** (if all conditions fail)

**Instance-Specific Guidance:**
- **CNY 20 off** is triggered by store-brand items and a subtotal ≥ CNY 200, even if other conditions like Saturday orders are present.
- **Free shipping** requires both Saturday/Sunday placement and app usage.
- **Double points** applies to first-time orders by members, overriding other conditions.
- **No promotion** is the fallback unless one of the three conditions is met.

**Unresolved Alternatives:**
- **H05** and **H11** conflict with the default rule, suggesting possible exceptions (e.g., hidden criteria for "No promotion" when subtotal ≥ CNY 200 but no store-brand item). Further data is needed to clarify.