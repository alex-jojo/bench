---
name: MX-mx04-h04
description: |
  **Provisional Skill**
---

**Provisional Skill**  
When a deadline is explicitly stated (d) and the sender is an executive (e) requesting urgent action (f), the priority is **P1**, not P2. This overrides urgency requests (f) unless a service failure (a) or blocked customer work (b) with no workaround (c) applies.  

**Observations from H04**:  
- **d** (deadline) and **e** (executive) and **f** (urgent request) are all true.  
- The submitted **P2** was incorrect, confirming that **d** takes precedence over **f** in this priority hierarchy.  
- **a**, **b**, and **c** are false, so higher priorities (P0) are not triggered.  

**Unresolved Alternatives**:  
- The exact condition mapping (e.g., whether **d** alone maps to P1 or requires **e**/**f**) is not fully confirmed. Future cases should test if **d** alone (without **e**/**f**) still triggers P1.  
- The role of **e** and **f** in combination with **d** remains ambiguous.  

**Instance-Specific Guidance**:  
- Prioritize **d** (deadline) first. If true, assign **P1** unless **a** or **b** with **c** are also true.  
- **e** and **f** may elevate urgency but do not override **d** in this context.
