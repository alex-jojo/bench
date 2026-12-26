---
name: OD-od03-h19
description: |
  Skill for Instance H19
---

```markdown
# Skill for Instance H19

**Observations:**
- Order placed via app (c = true) and includes a store-brand item (e = true) triggers "Free shipping".
- Other conditions (e.g., a = true, d = false, f = false) do not override this.

**Provisional Rule:**
If the order is placed via the app **AND** includes a store-brand item, apply **"Free shipping"**.

**Unresolved Alternatives:**
- Could other combinations (e.g., a + e, c + d) also trigger "Free shipping"? Not ruled out by this example.
- The exact ordering of conditions remains unspecified, but this case confirms c ∧ e → "Free shipping".

**Instance-Specific Guidance:**
Prioritize checking for (c ∧ e) first when evaluating promotions for app orders with store-brand items.
```
