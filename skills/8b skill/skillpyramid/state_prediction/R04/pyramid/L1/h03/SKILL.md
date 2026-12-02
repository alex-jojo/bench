---
name: state-prediction-r04-h03
description: |
  Skill Output
---

### Skill Output

**Skill:**  
Before pressing a button, classify its assigned pair using the track relationship classifier. The classification depends on the current track state and connectivity.  

**Applicability:**  
This rule applies to all button presses in the instance, as the same button always toggles the same track. The classification before a press is determined by the current state of the map, including all existing tracks.  

**Unresolved Cases:**  
While the trajectory shows indirect routes exist when the direct track is absent (e.g., BE in step 2), it does not confirm whether **disconnected** states are ever possible. For example, if the map were reduced to only tracks AC, AD, and AE, stations B and D might be disconnected. However, the evidence from the provided trajectory does not rule out this possibility.  

**Example from Trajectory:**  
- **Step 1 (K3: BE):** Direct (BE is present).  
- **Step 2 (K3: BE):** Indirect (BE absent, but B-A-E exists).  
- **Step 3 (K2: CD):** Indirect (CD absent, but C-A-D exists).  
- **Step 4 (K3: BE):** Indirect (BE absent, but B-A-E exists).  
- **Step 5 (K1: AB):** Indirect (AB absent, but A-D-B exists).  

[reuse skill: track-relationship-classifier | when: before button press | provides: direct/indirect/disconnected classification]

**Workflow:**  
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier | when: before button press | provides: direct/indirect/disconnected classification] to determine if the assigned pair is **direct**, **indirect**, or **disconnected** based on the current map state.  

**Verification:**  
- Confirm classification aligns with trajectory examples (e.g., K1: AB becomes direct when track is present)  
- Validate that the classifier's output matches the expected classification logic  

**Constraints / Guardrails:**  
- Classification is based solely on the map state **before** the button press  
- Does not account for button effects (toggling) or future state changes  
- Relies on the track relationship classifier's accuracy for connectivity analysis

**Output**  
- **direct**: Track exists between assigned pair  
- **indirect**: No direct track but stations are connected via other tracks  
- **disconnected**: No direct or indirect path exists
