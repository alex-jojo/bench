---
name: state-prediction-r11-h12
description: |
  Provisional Skill for Button Press Effects with Track Toggle Reuse
---

### Provisional Skill for Button Press Effects

**K2 (CD):**  
- **When the relationship between C and D is *indirect* (no direct track but connected via other stations), pressing K2 adds the track CD.**  
- **When the relationship is *direct* (track CD exists), pressing K2 removes CD.**  
  - **Evidence:**  
    - Step 2 (H12): Before CD was absent (indirect), after press added CD.  
    - Step 3 (H12): Before CD was present (direct), after press removed CD.  
  - **Implementation:**  
    [reuse skill: track-toggle-inspection-pair | when: K2 button press | provides: toggle CD track presence/absence]

**K1 (AB) and K3 (BE):**  
- **No consistent rule established** from this trajectory.  
  - **K1 (AB):** Pressing it in step 4 removed BC (unrelated to AB) despite the relationship between A and B being *disconnected*.  
  - **K3 (BE):** Pressing it in step 5 removed CE (unrelated to BE) when the relationship was *indirect*; in step 6, it added AE (unrelated to BE) when the relationship was *disconnected*.  

**Unresolved Cases:**  
- The effect of K1 and K3 cannot be determined from this trajectory due to inconsistent outcomes unrelated to their inspection pairs.  
- The first step of H12 (K2 press adding DE instead of CD) conflicts with the observed pattern but may indicate an error or untested edge case.  

**Applicability:**  
- Use the K2 rule for direct/indirect relationships between C and D via the track-toggle-inspection-pair skill.  
- Avoid assumptions about K1/K3 until further data is available.
