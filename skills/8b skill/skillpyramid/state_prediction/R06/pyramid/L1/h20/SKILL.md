---
name: state-prediction-r06-h20
description: |
  Skill: Track Toggle via Inspection Pair with Connectivity Check
---

### Skill: Track Toggle via Inspection Pair with Connectivity Check

**Applicability:**  
Pressing a button toggles the track corresponding to its inspection pair. For example:  
- **K1 (AB)** toggles the **AB** track.  
- **K2 (CD)** toggles the **CD** track.  
- **K3 (BE)** toggles the **BE** track.  

**Observations:**  
1. **Relationship Classification:**  
   - Uses [reuse skill: track-presence-connectivity-check | when: checking station relationship | provides: direct/indirect/disconnected classification] to determine pre-press states.  
   - If the inspection pair’s track is **present** (direct), pressing the button **removes** it.  
   - If the track is **absent** (disconnected), pressing the button **adds** it.  
   - If no route exists between the pair (indirect), the button press may alter other tracks, but the inspection pair’s relationship is still determined by the presence of its track.  

2. **Trajectory Evidence:**  
   - **K3 (BE):**  
     - Step 3: BE is removed (track absent → added).  
     - Step 8: BE is added (track absent → added).  
   - **K1 (AB):**  
     - Step 5: AB is added (track absent → added).  
     - Step 7: AE is removed (track present → removed). *(Unresolved discrepancy: AE is not the inspection pair track.)*  
   - **K2 (CD):**  
     - Step 2: CD is added (track absent → added).  
     - Step 6: BC is added (track absent → added). *(Unresolved discrepancy: BC is not the inspection pair track.)*  

**Unresolved Cases:**  
- **K1 (AB) and K2 (CD):**  
  In some steps, the button press affects tracks unrelated to the inspection pair (e.g., K1 toggles AE, K2 toggles BC). This suggests the rule may have exceptions or additional context not captured by the inspection pair alone.  

**Conclusion:**  
The primary rule is that pressing a button toggles its inspection pair track. However, the trajectory contains exceptions where other tracks are modified, indicating potential untested rules or contextual factors. The skill assumes the inspection pair track is the target of the edit, with the relationship (direct/indirect/disconnected) determined by the track’s presence via the shared skill.
