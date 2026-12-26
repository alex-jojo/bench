---
name: state-prediction-r11-h15
description: |
  Skill for classifying BE connectivity after toggling track based on pre-press state
---

### Skill:  
**Button K3 (BE) toggles the direct connection between B and E.**  
- **If the pair is indirect (no direct track, but connected via other stations)**: Pressing K3 adds the BE track, making the relationship **direct**.  
- **If the pair is direct (BE track exists)**: Pressing K3 removes the BE track, making the relationship **disconnected**.  
- **If the pair is disconnected (no route)**: Pressing K3 adds the BE track, making the relationship **direct**.  

**Applicability**: This rule applies when the button K3 is pressed in any state of the map. The effect depends on the pre-press classification of the BE pair.  

**Unresolved Cases**:  
- If the pair is **indirect** but the BE track is already present (contradicting the classification), the toggle would remove it, but this scenario is not observed in the trajectory.  
- The trajectory does not test the case where the pair is **disconnected** and the BE track is removed (though the rule implies it would be added).  

**Evidence**:  
- **Trajectory H15** shows K3 toggling BE in steps where the pair transitions between indirect → direct → disconnected (steps 1, 7, and 3).  
- The terminal reward confirms the sequence of toggles achieves the goal.  

**Note**: The rule is derived from observed transitions in the trajectory, not from a single example. Alternative explanations (e.g., K3 affecting other tracks) are ruled out by the consistent toggling of BE.

## Workflow
[reuse skill: toggle-track-between-stations | when: K3 is pressed | provides: toggles BE track presence]  
1. Identify the button press (K3) and its assigned station pair (BE).  
2. Check the current classification of the BE pair (direct, indirect, disconnected).  
3. The toggle operation modifies the track state, which affects the classification.  
4. Determine the new classification based on the updated track state.  

## Verification
- Confirm the BE track's presence/absence matches the toggle logic (added/removed based on pre-press classification).  
- Ensure no other tracks are modified.  

## Constraints / Guardrails
- Only the BE track is modified, per the inspection_pair assignment.  
- The toggle behavior is deterministic and does not depend on other tracks.  
- The same button always toggles the same track, regardless of prior state.
