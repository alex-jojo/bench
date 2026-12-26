---
name: state-prediction-r05-h13
description: |
  Provisional Skill for Trajectory H13 with track-toggle reuse
---

### Provisional Skill for Trajectory H13

**Supported Rules:**
- **K1 (AB):**  
  - When the pair **AB is disconnected**, pressing K1 **adds AB**.  
  - When the pair **AB is direct**, pressing K1 **removes AB** (but trajectory data shows DE added instead; this is an untested possibility).  

- **K3 (BE):**  
  - When the pair **BE is indirect**, pressing K3 **adds BE**.  
  - When the pair **BE is direct**, pressing K3 **removes BE**.  

**Unresolved Cases:**  
- The action of K1 in step 3 (adding DE instead of toggling AB) contradicts the inspection_pairs mapping (K1: AB). This may indicate a data inconsistency or an untested edge case where K1 affects a different track.  

**Applicability:**  
- Rules for K3 are consistent with trajectory steps (steps 2 and 4).  
- Rules for K1 are partially supported (step 1 and 4), but step 3’s behavior is ambiguous and requires further testing.  

**Citations:**  
- Step 1: K1 added AB (disconnected AB).  
- Step 2: K3 added BE (indirect BE).  
- Step 4: K3 removed BE (direct BE).  
- Step 3: K1 added DE (direct AB; untested possibility).

[reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: toggle track based on relationship state]
