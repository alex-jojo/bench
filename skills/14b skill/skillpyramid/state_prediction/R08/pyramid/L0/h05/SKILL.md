---
name: state-prediction-r08-h05
description: |
  Skill: Button Action Rules for Inspection Pairs
---

### Skill: Button Action Rules for Inspection Pairs

**Supported Rules:**
1. **K1 (AB)**:  
   - **When**: The relationship between A and B is *indirect* (connected via other stations).  
   - **Action**: Add the track **AB**.  
   - **Evidence**: Trajectory H05, Step 2 (before: indirect, after: added AB).  

2. **K3 (BE)**:  
   - **When**: The relationship between B and E is *direct* (track BE exists).  
   - **Action**: Remove the track **BE**.  
   - **Evidence**: Trajectory H05, Step 1 (before: direct, after: removed BE).  

**Unresolved Cases:**  
- **K2 (CD)**: No consistent rule identified. Examples include removing BC (Step 3) and adding DE (Step 5) under different relationships.  
- **K3 (BE)**: Adding CD in Step 6 (indirect relationship) is untested and may not align with earlier patterns.  

**Applicability:**  
- Rules for K1 and K3 are supported by single confirmed examples.  
- Other cases require further testing to confirm or refute potential patterns.  

**Trajectory Reference:**  
- H05: Steps 1 (K3 direct → remove BE), 2 (K1 indirect → add AB).
