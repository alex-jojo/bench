---
name: state-prediction-r11-h03
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
For each button press, if the inspection pair's stations are **directly connected** (track present), the button **removes** that track. If the pair is **indirectly connected** or **disconnected** (track not present), the button **adds** the track between them.  

**Applicability:**  
- **K1 (AB):**  
  - *Direct* (track present) → **Remove AB** (observed in H03 step 1).  
  - *Indirect* (track not present, connected via other stations) → **Add AB** (e.g., H03 step 4, where AB was not present but the press had no effect, suggesting a potential exception or untested case).  

- **K2 (CD):**  
  - *Indirect* (track not present, connected via C-E-D) → **Add CD** (observed in H03 step 2).  
  - *Direct* (track present) → **Remove CD** (observed in H03 step 5).  

- **K3 (BE):**  
  - *Indirect* (track not present, connected via C-E) → **Add BE** (e.g., H03 step 6, where BE was present and removed, suggesting a discrepancy in step 3).  
  - *Direct* (track present) → **Remove BE** (observed in H03 step 6).  

**Unresolved Cases:**  
- **H03 step 3:** K3 (BE) is *indirect* (BE not present, connected via C-E), but the action removed **CE** instead of adding BE. This contradicts the rule, suggesting either an untested possibility (e.g., the button may target a different track) or an error in the trajectory.  
- **H03 step 4:** K1 (AB) is *indirect* (AB not present, connected via D-E-B), but the action had no effect. This could indicate an untested case where the button fails to add the track (e.g., due to a constraint) or a data inconsistency.  

**Conclusion:**  
The rule holds for most observed steps, but exceptions in H03 steps 3 and 4 require further investigation. The skill prioritizes the consistent pattern of toggling the inspection pair's track based on its pre-press relationship.  

**Trajectory Evidence:**  
- **H03 step 1:** K1 (AB) direct → remove AB ✅  
- **H03 step 2:** K2 (CD) indirect → add CD ✅  
- **H03 step 5:** K2 (CD) direct → remove CD ✅  
- **H03 step 6:** K3 (BE) direct → remove BE ✅  
- **H03 step 3/4:** Conflicting or untested cases ⚠️
