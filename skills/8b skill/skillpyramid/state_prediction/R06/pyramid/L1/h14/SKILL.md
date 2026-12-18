---
name: state-prediction-r06-h14
description: |
  Skill: Button Press Effects on Track Relationships with Track Analysis
---

### Skill: Button Press Effects on Track Relationships with Track Analysis

**Supported Rules**  
- **K1 (AB)**: Toggles the track between A and B.  
- **K2 (CD)**: Toggles the track between C and D.  
- **K3 (BE)**: Toggles the track between B and E.  

**Applicability**  
Each button press toggles the track between its assigned inspection pair (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE). This is consistent with the trajectory steps where:  
- Pressing **K1** in step 2 adds AB (initially absent).  
- Pressing **K3** in step 3 adds BE (initially absent).  
- Pressing **K2** in step 4 adds CD (initially absent).  

**Unresolved Cases**  
- **Trajectory H14** shows inconsistencies:  
  - Step 1: Pressing **K3** (BE) removes AD (not part of the inspection pair).  
  - Step 4: Pressing **K2** (CD) adds DE (not the inspection pair).  
 These suggest possible errors in the trajectory or unaccounted rules (e.g., indirect effects). However, the majority of steps align with the toggle rule for inspection pairs.  

**Workflow**  
1. **Pre-Press Analysis**:  
   [reuse skill: track-presence-connectivity-check | when: "before button press" | provides: "relationship classification"]  
   Use the output of this skill to determine the pre-press relationship for the inspection pair.  
2. **Button Press Execution**:  
   Toggle the track between the inspection pair stations (e.g., K1 toggles AB).  
3. **Post-Press Analysis**:  
   Re-evaluate connectivity using the same track presence check to assess new relationships.  

**Verification**  
- Confirm the pre-press relationship classification matches the output of `track-presence-connectivity-check`.  
- Validate that button presses correctly toggle the inspection pair track.  
- Ensure post-press connectivity assessments align with updated track states.  

**Constraints / Guardrails**  
- Only evaluates the inspection pair's relationship, not other tracks  
- Assumes tracks are undirected (AB and BA are equivalent)  
- Does not account for indirect effects beyond the inspection pair's toggle  

**Output**  
- Updated track state after button press  
- Post-press relationship classification (direct/indirect/disconnected)
