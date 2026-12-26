---
name: MX-mx01-h14
description: |
  **Skill:**
---

**Skill:**  
When a service failure (a) and business impact (b) are present but a workaround exists (¬c), the priority is **not** P0. The presence of a deadline (d) without executive involvement (¬e) or urgent request (¬f) does not elevate the priority beyond the default. This case demonstrates that **P0 requires all three: a, b, and c (no workaround)**.  

**Observations:**  
- **a (service failure)** and **b (business impact)** are true, but **c (no workaround)** is **false** → **P0 condition fails**.  
- **d (deadline)** is true, but **e (executive)** and **f (urgent request)** are false → **P1/P2 conditions also fail**.  
- **Default** (P2) applies.  

**Unresolved Alternatives:**  
- Could the deadline (d) alone justify a higher priority (e.g., P1)? Not without **e** or **f** being true.  
- Trajectory **H14** confirms that **a + b + ¬c** does **not** trigger P0.  

**Guidance:**  
- **P0** requires **a + b + c** (no workaround).  
- **P1** requires **d + e** or **f**.  
- Otherwise, use **P2** (default).  

**Cited Trajectory:** H14
