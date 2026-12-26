---
name: state-prediction-r12-h14
description: |
  Skill: Button Press Toggles Track Between Pair with Relationship Check
---

### Skill: Button Press Toggles Track Between Pair with Relationship Check  
**Applicability:** Each button press toggles the track between the pair specified in `inspection_pairs`. The classification of the pair before the press is determined by evaluating track presence and connectivity using a reusable relationship checker.  

**Observed Rules:**  
- **Toggling Behavior:** Pressing a button adds/removes the track between the pair. For example:  
  - In trajectory **H14**, pressing **K3 (BE)** removed the BE track (initially present) in step 1.  
  - Pressing **K2 (CD)** removed CD (present) in step 3 and added it again (absent) in step 4.  
- **Classification Before Press:**  
  - If the track exists, the pair is **direct** (e.g., **BE** in initial state).  
  - If the track is absent but connected via other tracks (e.g., **AB** in step 2, connected via AC and AD), the pair is **indirect**.  
  - If no route exists (e.g., **AB** in initial state), the pair is **disconnected**.  

**Unresolved Cases:**  
- **Ambiguity in Track Addition/Removal:** The first step of H14 shows BE remaining after pressing K3, which contradicts expected toggling behavior. This could indicate an error in the trajectory or an untested interaction (e.g., multiple tracks affecting the same pair).  
- **Indirect Connections:** The classification of indirect routes depends on the presence of other tracks, which may vary across states.  

**Citations:**  
- **H14, step 1:** BE track toggled (present → absent).  
- **H14, step 2:** AB track added (absent → present).  
- **H14, step 3:** CD track removed (present → absent).  

**Workflow**  
1. **Determine Relationship:** [reuse skill: track-relationship-checker | when: assessing station connectivity | provides: direct/indirect/disconnected classification]  
2. **Toggle Track:** Invert the presence of the track between the pair (add if absent, remove if present).  
3. **Update Map State:** Reflect the toggle in the current map configuration.  

**Verification**  
- Confirm the classification matches the current map state and inspection pair.  
- Validate that indirect paths are evaluated through all possible intermediate stations.  

**Constraints / Guardrails**  
- Assumes tracks are undirected (AB = BA).  
- Does not account for button press effects—only evaluates the current map state.  
- Requires a complete and accurate map state for reliable classification.  

**Output**  
- Updated map state with toggled track  
- Classification of the inspection pair before the press (direct/indirect/disconnected)
