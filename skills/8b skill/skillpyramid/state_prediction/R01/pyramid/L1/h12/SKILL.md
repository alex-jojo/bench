---
name: state-prediction-r01-h12
description: |
  Skill: Button Toggle Rule for Inspection Pairs with Reuse
---

### Skill: Button Toggle Rule for Inspection Pairs  
**Applicability:**  
- Pressing a button toggles the presence of the track corresponding to its inspection pair.  
- For example:  
  - **K1 (AB):** Removes AB if present, adds AB if absent.  
  - **K2 (CD):** Adds CD if absent, removes CD if present.  
  - **K3 (BE):** Adds BE if absent, removes BE if present.  

**Evidence from Trajectory H12:**  
- **K3 (BE):**  
  - Step 1: BE was absent → added.  
  - Step 4: BE was present → removed.  
- **K2 (CD):**  
  - Step 2: CD was absent → added.  
- **K1 (AB):**  
  - Step 3: AB was present → removed.  

**Unresolved Cases:**  
- If the inspection pair’s track is not in the initial map, the toggle behavior (add/remove) is confirmed. However, no evidence exists for scenarios where the track is neither present nor absent (e.g., if the track is not part of the map at all).  
- The rule assumes the button’s effect is deterministic and consistent with the toggle logic, but this relies on the observed trajectory.  

**Observations:**  
- The trajectory confirms that the same button can have different effects based on the pre-press state.  
- The skill is validated for the given instance but requires further testing for edge cases (e.g., multiple tracks, non-adjacent stations).  

**Citation:** Trajectory H12 demonstrates toggle behavior for all three buttons.

[reuse skill: track-presence-and-connectivity-checker | when: evaluating pre-press state | provides: determine relationship]

**Workflow:**  
1. **Evaluate Pre-Press State:**  
   - Use [reuse skill: track-presence-and-connectivity-checker | when: evaluating pre-press state | provides: determine relationship] to classify the inspection pair's relationship (direct/indirect/disconnected).  
2. **Apply Toggle Action:**  
   - If the track exists (direct), remove it.  
   - If the track is absent but stations are connected (indirect), remove it.  
   - If the track is absent and stations are disconnected, add it.  

**Verification:**  
- Confirm the classification matches the current map state and connectivity rules.  
- Validate against observed transitions in trajectories (e.g., H05, H12).  

**Constraints / Guardrails:**  
- Requires complete knowledge of the current track configuration.  
- Cannot infer connectivity without explicit track data (e.g., no BFS/DFS logic).  
- Assumes tracks are undirected (AB = BA).  

**Output:**  
- Updated track configuration after applying the toggle action based on pre-press state analysis.
