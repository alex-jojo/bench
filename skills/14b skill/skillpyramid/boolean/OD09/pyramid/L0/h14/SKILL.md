---
name: OD-od09-h14
description: |
  **Skill for Instance H14**
---

**Skill for Instance H14**  
If the customer is a **Member** (`b`) **and** the merchandise subtotal is **≥ CNY 200** (`d`), apply **"CNY 20 off"**.  

- **Supported by**: Trajectory H14 (facts `b` and `d` were true, and "CNY 20 off" was confirmed correct).  
- **Untested possibilities**: Whether `e` (store-brand item) or `f` (weekend order) could trigger "Free shipping" in other cases (e.g., if `b` and `d` were false).  
- **Ruled out**: Conditions relying on `a` (prior orders) or `c` (app channel) are irrelevant here, as they were false.  
- **Future guidance**: Prioritize checking `b` and `d` first. If both are true, apply "CNY 20 off" regardless of other facts.
