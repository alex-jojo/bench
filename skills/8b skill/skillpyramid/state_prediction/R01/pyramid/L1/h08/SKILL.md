---
name: state-prediction-r01-h08
description: |
  Skill that evaluates pre-press relationships for K3 (BE) using shared connectivity logic
---

### Skill: State Prediction H08  
**Purpose**  
Determines the pre-press relationship (direct/indirect/disconnected) for inspection pair BE before pressing K3, using shared track presence and connectivity logic.  

**When to Use**  
- When analyzing the pre-press state of BE for K3  
- Before applying a K3 press that toggles the BE track  

**Inputs / Expected Context**  
- Current track configuration (e.g., ["AD", "BD", "CE"])  
- Inspection pair BE  
- Button action K3  

**Workflow**  
1. [reuse skill: track-presence-and-connectivity-checker | when: checking pre-press relationship | provides: classification of direct/indirect/disconnected]  
2. **Apply K3 Rule**:  
   - If BE is absent → Pressing K3 adds it.  
   - If BE is present → Pressing K3 removes it.  
3. **Verify Consistency**:  
   - Confirm classification matches track state and connectivity rules.  
   - Note intermediate edits (e.g., DE removal) as external factors.  

**Verification**  
- Ensure classification aligns with observed transitions (e.g., H05, H12).  
- Validate K3 toggle behavior against track state changes.  

**Constraints / Guardrails**  
- Requires accurate track configuration input.  
- Cannot resolve connectivity without explicit track data.  
- Assumes undirected tracks (BE = EB).  

**Output**  
- **Classification**: Direct/Indirect/Disconnected for BE pre-press.  
- **Action Outcome**: Confirmed K3 toggles BE.
