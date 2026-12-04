---
name: state-prediction-r03-h02
description: |
  Provisional Skill for Instance using state-dependent track toggle
---

### Provisional Skill for Instance

**Skill:**  
Pressing a button modifies a track connected to its assigned inspection pair (AB, CD, BE) by delegating to the state-dependent toggle mechanism.

**Evidence:**  
- Observed instances (H02) show button presses (K1, K3, K2) modifying tracks (AD, BC, BD) based on pre-press relationships.  
- These actions align with the state-dependent toggle logic defined in [reuse skill: button-toggle-state-dependent-track | when: button press | provides: track toggle based on station relationship].

**Unresolved Cases:**  
- The exact mapping between inspection pairs and modified tracks requires validation across states.  
- Edge cases where multiple tracks could be toggled (e.g., K3 toggling BC/DE) remain untested.

**Applicability:**  
This skill applies to trajectory H02 and relies on the [reuse skill: button-toggle-state-dependent-track | when: button press | provides: track toggle based on station relationship] for core functionality.

## Workflow
1. Identify the pressed button (K1, K2, K3) and its assigned inspection pair (AB, CD, BE).  
2. [reuse skill: button-toggle-state-dependent-track | when: button press | provides: track toggle based on station relationship]  
   - This delegate handles determining the pre-press relationship and selecting the appropriate track to toggle.  
3. Confirm the modification aligns with the state-dependent toggle rules.  

## Verification
- Validate that the track modification matches the expected behavior of [reuse skill: button-toggle-state-dependent-track | when: button press | provides: track toggle based on station relationship].  
- Ensure the modified track is connected to the inspection pair's stations.  

## Constraints / Guardrails
- This skill assumes the delegate [reuse skill: button-toggle-state-dependent-track | when: button press | provides: track toggle based on station relationship] correctly handles state-dependent logic.  
- Edge cases requiring manual resolution (e.g., ambiguous track selection) are not addressed here.
