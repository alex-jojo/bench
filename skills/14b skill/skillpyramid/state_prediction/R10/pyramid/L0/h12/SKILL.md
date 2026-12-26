---
name: state-prediction-r10-h12
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Supported Rules:**
1. **K2 (CD):**  
   - *When the relationship between C and D is direct (track CD exists)*, pressing K2 **removes CD**.  
   - *Evidence:* Trajectory H12, Step 1: CD was removed after being present.  

2. **K3 (BE):**  
   - *When the relationship between B and E is disconnected (no track BE exists)*, pressing K3 **adds BE**.  
   - *Evidence:* Trajectory H12, Step 5: BE was added after being absent.  

3. **K1 (AB):**  
   - *When the relationship between A and B is indirect (connected via C)*, pressing K1 **adds a track connecting B to another station (e.g., BD)**.  
   - *Evidence:* Trajectory H12, Step 6: BD was added after A and B were indirectly connected via C.  

**Unresolved Cases:**  
- **K3 (BE):** In Step 2 of H12, pressing K3 when B and E were disconnected resulted in **removing AD** instead of adding BE. This contradicts the expected behavior, suggesting an untested possibility or a rule not yet confirmed.  
- **K2 (CD):** In Step 4 of H12, pressing K2 when C and D were disconnected resulted in **adding BC** instead of CD. This indicates an unresolved case where the target track differs from the inspection pair.  

**Applicability:**  
- The rules apply when the inspection pair's relationship matches the specified condition (direct, indirect, disconnected).  
- The target track may vary depending on the current map state, but the operation (add/remove) aligns with the relationship.  

**Limitations:**  
- The skill does not generalize to all possible states. For example, the effect of K2 when C and D are disconnected (Step 4) or K3 when B and E are disconnected (Step 2) remains ambiguous.  
- Additional evidence is needed to confirm whether the target track is always the inspection pair's track or if other patterns exist.  

**Trajectory Citations:**  
- H12, Step 1: K2 removed CD (direct).  
- H12, Step 5: K3 added BE (disconnected).  
- H12, Step 6: K1 added BD (indirect).  
- H12, Step 2: K3 removed AD (unresolved).  
- H12, Step 4: K2 added BC (unresolved).
