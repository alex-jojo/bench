---
name: state-prediction-r03-h14
description: |
  Skill: Button Action and Relationship Classification with Track Presence Check
---

### Skill: Button Action and Relationship Classification with Track Presence Check

#### Purpose  
Classify the pre-press relationship (direct/indirect/disconnected) of an inspection pair using the `track-presence-check` skill, then apply fixed track edits based on the button press.

#### When to Use  
- When analyzing the effect of a single button press on the track map.  
- When determining the initial relationship state of an inspection pair before applying an edit.  

#### Inputs / Expected Context  
- The current track map (set of present tracks).  
- The inspection pair (e.g., AB, CD, BE).  
- The button action (e.g., K1, K2, K3).  

#### Workflow  
1. **Classify Pre-Press Relationship:**  
   - Use [reuse skill: track-presence-check | when: <inspection pair> | provides: direct/indirect/disconnected] to determine the initial relationship state of the inspection pair.  
2. **Apply Button Edit:**  
   - Execute the fixed track edit associated with the button (e.g., K1 removes AD, K3 removes BC, K2 adds AE).  
3. **Update Track Map:**  
   - Modify the track map by adding or removing the specified track.  

#### Verification  
- Confirm the pre-press relationship classification matches the current track map.  
- Validate that the button's edit correctly modifies the track map (e.g., AD removed for K1).  

#### Constraints / Guardrails  
- Assumes the inspection pair's relationship is determined solely by the track-presence-check skill.  
- Edits are fixed per button and do not depend on the inspection pair's relationship.  

#### Rule Table  
| Button | Edit Target | Pre-Press Relationship Check |  
|--------|-------------|-------------------------------|  
| K1     | Remove AD   | [reuse skill: track-presence-check | when: AB | provides: direct/indirect/disconnected] |  
| K3     | Remove BC   | [reuse skill: track-presence-check | when: BE | provides: direct/indirect/disconnected] |  
| K2     | Add AE      | [reuse skill: track-presence-check | when: CD | provides: direct/indirect/disconnected] |  

#### Example  
- **Trajectory H14, Step 1:**  
  - **Before:** AB is present → [reuse skill: track-presence-check | when: AB | provides: direct]  
  - **Action:** K1 removes AD (not AB).  
  - **After:** AD is removed.  

#### Output  
- Updated track map after the button press.  
- Classification of the inspection pair's pre-press relationship.
