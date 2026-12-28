---
name: state-prediction-r05-h15
description: |
  Skill Output
---

### Skill Output

**Edit Rules for Buttons:**

- **K1 (AB):**  
  - **Pre-press relationship:** *Indirect* (stations A and B are connected via C/D).  
  - **Edit:** Remove a track connected to the inspection pair's stations (e.g., AC, BD, etc.).  
  - **Example:** In trajectory H15, pressing K1 when A and B are indirectly connected removed track **AC**.

- **K2 (CD):**  
  - **Pre-press relationship:** *Direct* (stations C and D are directly connected).  
  - **Edit:** Remove the inspection pair's track (CD).  
  - **Example:** In trajectory H15, pressing K2 when CD is present removed track **CD**.

- **K3 (BE):**  
  - **Pre-press relationship:** *Indirect* (stations B and E are connected via D/C).  
  - **Edit:** Add the inspection pair's track (BE).  
  - **Example:** In trajectory H15, pressing K3 when BE is indirectly connected added track **BE**.

---

**Provisional Skill:**  
The button's edit depends on the pre-press relationship of its inspection pair:  
- **Direct:** Remove the inspection pair's track.  
- **Indirect:** Remove a track connected to the inspection pair's stations.  
- **Disconnected:** Add the inspection pair's track.  

**Unresolved Cases:**  
- The action for **K3** in trajectory H15's final step (after BE is added) remains untested, as the relationship is still direct, but the track is not removed.  
- The rule for **K1** in the first step (removing AC) is consistent with the "indirect → remove connected track" pattern, but the exact target track (AC) depends on the map state.  

**Evidence from Trajectory H15:**  
- The relationship between A and B is *indirect* in step 1, leading to the removal of AC.  
- The relationship between C and D is *direct* in step 2, leading to the removal of CD.  
- The relationship between B and E is *indirect* in step 7, leading to the addition of BE.  

**Conclusion:**  
The rules align with the trajectory data for K1 (indirect → remove connected track), K2 (direct → remove track), and K3 (indirect → add track). However, the exact target track for K1 and K3 may vary depending on the map state, requiring further testing.
