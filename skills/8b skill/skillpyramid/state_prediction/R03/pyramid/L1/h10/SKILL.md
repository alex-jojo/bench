---
name: state-prediction-r03-h10
description: |
  Determines pre-press relationships using track presence checks to classify direct/indirect/disconnected connections.
---

### Skill: Button Press Effects and Relationship Classification

#### **Supported Rules**
1. **Button Press Effect**: Each button toggles the track between the stations in its inspection pair.  
   - **K1 (AB)**: Toggles the AB track.  
   - **K2 (CD)**: Toggles the CD track.  
   - **K3 (BE)**: Toggles the BE track.  

#### **Applicability**
- **K1 (AB)**: In the initial state of trajectory H10, AB is absent (disconnected). Pressing K1 adds it (direct).  
- **K2 (CD)**: CD is absent in the initial state (disconnected). Pressing K2 adds it (direct).  
- **K3 (BE)**: BE is present in the initial state (direct). Pressing K3 removes it (disconnected).  

#### **Workflow**
1. [reuse skill: track-presence-check | when: inspecting track presence | provides: direct/indirect/disconnected classification]  
2. Apply the button press effect (toggle the inspection pair's track).  
3. Re-evaluate the relationship state using the updated track configuration.  

#### **Verification**
- Confirm the initial relationship classification matches the track-presence-check output.  
- Validate that the button press correctly toggles the inspection pair's track.  

#### **Constraints / Guardrails**
- Assumes the track-presence-check skill accurately identifies direct/indirect/disconnected states.  
- Does not account for indirect effects beyond the inspection pair's track.  

#### **Output**
- Pre-press relationship classification (direct/indirect/disconnected) for the inspection pair.  
- Post-press relationship state after applying the button effect.
