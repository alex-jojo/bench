---
name: state-prediction-r07-h02
description: |
  Provisional Skill for Instance H02
---

### Provisional Skill for Instance H02

**Rule:**  
When the assigned pair is **disconnected**, pressing the button **adds a track** that connects to the assigned pair. When the assigned pair is **direct** (a track exists), pressing the button **removes a track** (not necessarily the assigned pair's track). If the assigned pair is **indirect** (connected via other stations), the button's effect is **untested** in this trajectory.

**Evidence from Trajectory H02:**  
- **Step 1 (K3, BE):**  
  - Before: B and E are **disconnected** (no direct or indirect path).  
  - Action: Pressing K3 adds **DE** (connects E to D, which is connected to B via BD). This aligns with the rule: a disconnected pair triggers a track addition to connect to the pair.  
- **Step 2 (K2, CD):**  
  - Before: C and D are **disconnected** (no path).  
  - Action: Pressing K2 adds **BE** (connects B to E, which is connected to D via DE). Again, a disconnected pair triggers a track addition to connect to the pair.  
- **Step 3 (K1, AB):**  
  - Before: A and B are **direct** (AB is present).  
  - Action: Pressing K1 adds **CE** (removes AB and adds CE). This aligns with the rule: a direct pair triggers a track removal (AB).  
- **Step 4 (K3, BE):**  
  - Before: B and E are **direct** (BE is present).  
  - Action: Pressing K3 removes **AB** (not BE). This aligns with the rule: a direct pair triggers a track removal (AB).  
- **Step 7 (K1, AB):**  
  - Before: A and B are **disconnected** (AB was removed earlier).  
  - Action: Pressing K1 adds **AC** (connects A to C, which is connected to E via CE). This aligns with the rule: a disconnected pair triggers a track addition to connect to the pair.  

**Unresolved Cases:**  
- **Indirect relationship** (assigned pair connected via other stations) is **untested** in this trajectory.  
- The specific track added/removed when the pair is disconnected or direct is **context-dependent** (e.g., adding DE for BE, adding CE for AB).  

**Conclusion:**  
The button press behavior depends on the **relationship of the assigned pair** (disconnected → add a connecting track; direct → remove a track). This rule is supported by the trajectory but requires further testing for indirect cases.  

---  
**Citations:**  
- Step 1: K3 (BE) on disconnected → adds DE (H02-step1).  
- Step 2: K2 (CD) on disconnected → adds BE (H02-step2).  
- Step 3: K1 (AB) on direct → removes AB (H02-step3).  
- Step 4: K3 (BE) on direct → removes AB (H02-step4).  
- Step 7: K1 (AB) on disconnected → adds AC (H02-step7).
