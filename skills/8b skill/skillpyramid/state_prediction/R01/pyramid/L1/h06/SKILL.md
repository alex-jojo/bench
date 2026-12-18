---
name: state-prediction-r01-h06
description: |
  Applies track edit rules based on inspection pairs and pre-press relationship checks using a dedicated tracker
---

### Skill: Track Edit Rules Based on Inspection Pairs

**Purpose**  
Applies toggle rules to inspection pairs while using a dedicated skill to classify pre-press relationships.

**When to Use**  
- When executing button presses that modify track presence  
- After determining the pre-press relationship between inspection pairs  

**Inputs / Expected Context**  
- Current track configuration  
- Inspection pair (e.g., AB, CD, BE)  
- Button action (e.g., K1, K2, K3)  

**Workflow**  
1. **Classify Pre-Press Relationship**:  
   ```text
   [reuse skill: track-presence-and-connectivity-checker | when: relationship classification | provides: direct/indirect/disconnected]
   ```  
2. **Apply Toggle Rule**:  
   - **K1 (AB):** Toggles the presence of track **AB**.  
   - **K2 (CD):** Toggles the presence of track **CD**.  
   - **K3 (BE):** Toggles the presence of track **BE**.  

**Verification**  
- Confirm the toggle action matches the inspection pair's track.  
- Validate that the pre-press classification aligns with the current map state.  

**Constraints / Guardrails**  
- Requires accurate track configuration input.  
- Cannot infer connectivity without explicit track data.  
- Assumes tracks are undirected (AB = BA).  

**Output**  
- Updated track configuration after applying the toggle rule.
