---
name: state-prediction-r04-h01
description: |
  Skill: Button Toggle Rule with Track Classification
---

### Skill: Button Toggle Rule with Track Classification  
**Supported Rule:**  
Pressing a button toggles the track between the two stations specified in `inspection_pairs`. Before applying the toggle, classify the relationship between the assigned pair as direct, indirect, or disconnected using the track-relationship-classifier.

**Applicability:**  
This rule applies when the button is pressed in any state. The effect is deterministic: the track between the two stations is added if absent, or removed if present. Classification occurs **before** the toggle to inform decision-making.

**Observations from Trajectory H01:**  
- **K1 (AB)**: Adds/removes AB track.  
- **K3 (BE)**: Adds/removes BE track.  
- **K2 (CD)**: Adds/removes CD track.  
- **Classification Step**: Before toggling, the track-relationship-classifier confirms the current state (e.g., AB is direct when present, disconnected when absent).  

**Unresolved Cases:**  
- **Step 2** in H01 shows an unexpected addition of CE after pressing K1. This contradicts the rule, suggesting a possible error in the trajectory or a misinterpretation of the steps. However, the rule is validated by other steps (e.g., K1 toggling AB, K3 toggling BE).  
- **AC** in the final goal is not directly addressed by any button. This implies that AC may be added via an indirect route (e.g., through existing tracks like AD and AE) or via an untested mechanism (e.g., a hidden rule).  

**Conclusion:**  
The rule holds for K1, K2, and K3 as per the trajectory. Unexplained additions like CE or AC require further investigation but do not invalidate the core toggle rule.

## Workflow
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier | when: before button press | provides: track relationship classification] to determine the current state of the assigned pair (direct, indirect, or disconnected).  
2. **Toggle Track**: Apply the toggle action to the track between the two stations specified in `inspection_pairs`.  

## Verification
- Confirm classification matches the current map state (before toggle).  
- Validate toggle effect matches inspection_pairs (track added if absent, removed if present).  
- Ensure classification aligns with trajectory examples (e.g., K1: AB becomes direct when track is present).  

## Constraints / Guardrails
- Classification is based solely on the map state **before** the button press.  
- Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B).  
- Disconnected states occur when no direct or indirect path exists.  
- Does not account for button effects (toggling) or future state changes.
