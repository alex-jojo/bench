---
name: state-prediction-r04-h10
description: |
  Determines button press effects by reusing track relationship classification
---

### Skill: Button Press Effects on Track Connectivity  

**Rules:**  
1. **Toggling Behavior:** Pressing a button toggles the existence of the track between its assigned pair (e.g., K1 toggles AB).  
2. **Relationship Classification Before Press:**  
   - **Direct**: Track exists between assigned pair  
   - **Indirect**: No direct track exists but stations are connected via other tracks  
   - **Disconnected**: No route connects the stations  

**Applicability:**  
- Classification depends on the current track state **before** the button press.  
- Same button may yield different classifications based on context (e.g., K1: AB may be indirect or disconnected depending on other tracks).  

**Unresolved Cases:**  
- **Indirect vs. Disconnected:** Requires checking for alternative routes. For example, in step 3 (K1: AB), stations A and B may be disconnected but connected via C in step 7.  
- **Button Effects:** Toggling a track may indirectly affect other relationships (e.g., adding CD in step 5 impacts connectivity for other pairs).  

**Evidence from Trajectory H10:**  
- **K3 (BE):**  
  - Step 1: Direct (BE exists)  
  - Step 4: Disconnected (BE absent, no route)  
  - Step 6: Indirect (BE absent, but B-E connected via C-D-E)  
- **K2 (CD):**  
  - Step 2: Indirect (C-D connected via B)  
  - Step 5: Disconnected (CD absent, no route)  
- **K1 (AB):**  
  - Step 3: Disconnected (AB absent, no route)  
  - Step 7: Indirect (AB absent, connected via C)  

**Conclusion:**  
The relationship before a press is determined by the current track configuration. While the button toggles the direct track, indirect or disconnected states depend on existing routes. No rule can be generalized beyond this context.

[reuse skill: track-relationship-classifier | when: evaluating station pair relationships | provides: direct/indirect/disconnected classification]

## Workflow  
1. **Identify Button Pair**: Use `inspection_pairs` to determine the station pair for the pressed button (e.g., K1 → AB).  
2. **Classify Relationship**:  
   - Use [reuse skill: track-relationship-classifier | when: evaluating station pair relationships | provides: direct/indirect/disconnected classification] to determine the current state.  
3. **Apply Toggle**: Toggle the track between the assigned pair (add if absent, remove if present).  

## Verification  
- Confirm classification matches the current map state (before toggle).  
- Validate toggle effect matches `inspection_pairs` (track added/removed).  
- Ensure classification aligns with trajectory examples (e.g., K1: AB becomes direct when track is present).  

## Constraints / Guardrails  
- Classification is based solely on the map state **before** the button press.  
- Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B).  
- Disconnected states occur when no direct or indirect path exists.  
- Relies on `track-relationship-classifier` for connectivity analysis.  
- Does not account for button effects (toggling) or future state changes.  

## Output  
- **direct**: Track exists between assigned pair  
- **indirect**: No direct track but stations are connected via other tracks  
- **disconnected**: No direct or indirect path exists
