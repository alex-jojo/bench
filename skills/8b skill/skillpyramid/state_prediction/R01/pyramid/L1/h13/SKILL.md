---
name: state-prediction-r01-h13
description: |
  Skill: Button Edit Rules with Reuse for Relationship Classification
---

### Skill: Button Edit Rules with Reuse for Relationship Classification

#### **Supported Rules**
- **K1 (AB)**: Toggles the presence of track **AB**.  
  - **Action**: If AB is present, remove it; if absent, add it.  
- **K2 (CD)**: Toggles the presence of track **CD**.  
  - **Action**: If CD is present, remove it; if absent, add it.  
- **K3 (BE)**: Toggles the presence of track **BE**.  
  - **Action**: If BE is present, remove it; if absent, add it.  

#### **Relationship Classification Logic**
For any inspection pair (e.g., AB, CD, BE), the relationship before a button press is determined by:  
[reuse skill: track-presence-and-connectivity-checker | when: evaluating pre-press state | provides: direct/indirect/disconnected classification]  

#### **Workflow**
1. **Pre-Press State Evaluation**:  
   - For the inspection pair (e.g., AB, CD, BE), invoke `track-presence-and-connectivity-checker` with the current track configuration to classify the relationship as direct, indirect, or disconnected.  
2. **Apply Button Action**:  
   - Toggle the specified track (AB, CD, or BE) based on its current presence.  
   - Ensure the edit operation (add/remove) aligns with the pre-press classification logic.  

#### **Verification**
- Confirm the classification matches the current map state and connectivity rules.  
- Validate that the toggle action correctly modifies the track presence while preserving other tracks.  

#### **Constraints / Guardrails**
- Requires complete knowledge of the current track configuration.  
- Cannot infer connectivity without explicit track data.  
- Assumes tracks are undirected (AB = BA).  
- Relies on `track-presence-and-connectivity-checker` for accurate pre-press relationship classification.
