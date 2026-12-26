---
name: OD-od08-h08
description: |
  **Provisional Skill for Instance H08**
---

**Provisional Skill for Instance H08**  
If the merchandise subtotal is at least CNY 200 (fact d), prioritize **"Free shipping"** over other promotions. This overrides the "CNY 20 off" label submitted, as the correct promotion here is **"Free shipping"** (trajectory ID: H08).  

**Unresolved Alternatives**:  
- The conditions for "Double points" or "No promotion" remain untested in this case.  
- The exact ordering of conditions (e.g., whether d is evaluated before b/f) is not fully clarified, but the feedback confirms that d triggers "Free shipping" instead of "CNY 20 off".  

**Instance-Specific Guidance**:  
For future cases with fact d (subtotal ≥ CNY 200), apply **"Free shipping"** unless a higher-priority condition (e.g., app usage + other facts) is met.
