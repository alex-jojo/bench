---
name: button-toggle-with-classifier
description: |
  Toggles tracks based on inspection_pairs while using track-relationship-classifier for pre-button classification
---

### Skill: Button Toggle with Track Classification

**Supported Rules:**  
- **K1 (AB)**: Toggles the track between stations A and B.  
- **K2 (CD)**: Toggles the track between stations C and D.  
- **K3 (BE)**: Toggles the track between stations B and E.  

**Applicability:**  
- Pressing a button adds the track if absent, or removes it if present.  
- Each button press affects **only** the track specified in its `inspection_pair`.  
- The button's effect is deterministic and consistent across all states.  

**Workflow Enhancements:**  
[reuse skill: track-relationship-classifier | when: evaluating station pair connectivity | provides: direct/indirect/disconnected classification]  
1. **Pre-Button Check**: Use `track-relationship-classifier` to classify the inspection_pair's connectivity state (direct, indirect, disconnected) based on current tracks.  
2. **Execute Toggle**: Apply the button's track toggle effect as defined by its `inspection_pair`.  

**Verification:**  
- Confirm `track-relationship-classifier` outputs align with expected classifications (e.g., K1: AB becomes direct when track is present).  
- Validate that button effects follow inspection_pair rules without unintended side effects.  

**Constraints / Guardrails:**  
- Relies on `track-relationship-classifier` for accurate connectivity assessments.  
- Classification is based solely on the map state **before** the button press.  
- Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B).  
- Disconnected states occur when no direct or indirect path exists.  
- Does not account for button effects (toggling) or future state changes.  

**Output:**  
- **direct**: Track exists between assigned pair  
- **indirect**: No direct track but stations are connected via other tracks  
- **disconnected**: No direct or indirect path exists  
- Updated track state after button press
