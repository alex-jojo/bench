---
name: state-prediction-r11-h02
description: |
  Skill: Button Toggles Assigned Track using shared track toggle operation
---

### Skill: Button Toggles Assigned Track  
**Applicability**: Pressing a button toggles the track between the two stations assigned to it via `inspection_pairs`.  
**Supported by**:  
- **K1 (AB)**: Steps 2 and 5 show AB being removed and re-added, consistent with toggling.  
- **K2 (CD)**: Steps 4 and 6 show CD being added and removed, consistent with toggling.  
- **K3 (BE)**: Steps 3 and 7 show BE being added twice, implying toggling (assuming initial absence).  

**Unresolved Cases**:  
- **Step 1 (K3)**: The trajectory shows BE being removed despite not being present initially. This could indicate an error in the recorded state or an edge case where toggling behaves differently (e.g., removing an unrelated track). However, the majority of steps align with the toggle logic.  

**Rule**:  
Pressing a button adds or removes the track between its assigned stations, regardless of prior state. This rule applies universally for all buttons in this instance.  

**Caveats**:  
- The first step’s inconsistency may stem from an unobserved initial state or a transient error in the recorded trajectory.  
- No evidence contradicts the toggle mechanism for other steps.

## Workflow  
1. Identify the button press and its assigned station pair (e.g., K1 → AB).  
2. [reuse skill: toggle-track-between-stations | when: button press | provides: track toggle]  
3. Confirm the track's presence/absence matches the toggle logic.  
4. Ensure no other tracks are modified.  

**Verification**  
- Confirm the track's presence/absence matches the toggle logic.  
- Ensure no other tracks are modified.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is modified.  
- The toggle behavior is deterministic and does not depend on other tracks.  
- The same button always toggles the same track, regardless of prior state.  

**Output**  
- Updated track state with the toggled track's presence/absence.  
- No changes to tracks outside the inspection_pair assignment.
