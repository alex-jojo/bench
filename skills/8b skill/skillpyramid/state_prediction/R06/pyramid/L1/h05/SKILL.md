---
name: state-prediction-r06-h05
description: |
  Skill: Button Effects Based on Inspection Pairs and Track States with Connectivity Checks
---

### Skill: Button Effects Based on Inspection Pairs and Track States with Connectivity Checks

**Supported Rules:**
- **K1 (AB)**: Adds or removes **CD** based on the current state.  
  - *Applicability*: [reuse skill: track-presence-connectivity-check | when: evaluating AB relationship | provides: direct/indirect/disconnected classification]  
    If the relationship between A and B is **indirect** or **disconnected**, pressing K1 adds CD.  
  - *Example*: In step 2, pressing K1 added CD when A and B were connected via AE and BD (indirect path).  
- **K2 (CD)**: Adds **DE** when CD is absent and **BC** when CD is present.  
  - *Applicability*: [reuse skill: track-presence-connectivity-check | when: evaluating CD presence | provides: track presence status]  
    Pressing K2 toggles between adding DE (when CD is missing) and BC (when CD exists).  
  - *Example*: Step 1 added DE (CD absent), step 3 added BC (CD present).  
- **K3 (BE)**: Adds **BE** if it is absent.  
  - *Applicability*: [reuse skill: track-presence-connectivity-check | when: evaluating BE presence | provides: track presence status]  
    Pressing K3 adds BE directly when it is not present.  
  - *Example*: Step 4 added BE when it was missing.  

**Unresolved Cases:**  
- **K2 (CD)**: The rule for toggling between DE and BC is not explicitly defined. It may depend on additional contextual factors (e.g., other tracks in the map).  
- **K1 (AB)**: The exact condition for adding/removing CD is unclear. It may depend on the relationship between A and B (e.g., whether they are directly connected).  

**Observations from Trajectory H05:**  
- Pressing K2 (CD) in step 1 added **DE** (CD absent), and in step 3 added **BC** (CD present).  
- Pressing K1 (AB) in step 2 added **CD** when A and B were indirectly connected.  
- Pressing K3 (BE) in step 4 added **BE** when it was absent.  

**Key Insight:**  
The button's effect depends on the current state of the map. K2 toggles between adding DE and BC based on the presence of CD. K1 and K3 add specific tracks when their respective inspection pairs are not directly connected.  

**Untested Possibility:**  
K2 might add tracks connected to D or C (e.g., DE or BC) depending on the map's connectivity, but this requires further validation.  

**Citation:**  
Trajectory H05 demonstrates the rules for K1, K2, and K3. Step 1 and 3 show K2's toggle behavior, while step 2 and 4 show K1 and K3's direct additions.
