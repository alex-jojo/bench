---
name: state-prediction-r11-h07
description: |
  Classifies inspection pair connectivity using track toggle logic
---

### Skill: Button Press Toggles Direct Track Presence  
**Applicability**: When a button is pressed, it toggles the presence of the direct track between the two stations in its inspection pair.  

**Observations**:  
- **Direct Track**: If the inspection pair's track exists before the press, pressing the button removes it (e.g., K1: AB in step 2, where AB was present and removed).  
- **Disconnected Track**: If the inspection pair's track does not exist before the press, pressing the button adds it (e.g., K3: BE in step 1, where BE was absent and added; though the trajectory shows inconsistency, the skill assumes toggling logic).  
- **Indirect Connections**: Not directly affected by button presses. Indirect routes (e.g., A-E via C-D) depend on other tracks but are not altered by the button's action.  

**Unresolved Case**:  
- **Trajectory Inconsistency**: Step 1 in the provided trajectory shows BE being removed despite not being present, contradicting the toggle logic. This could indicate a data error or an untested edge case (e.g., button press removing non-existent tracks). However, the skill assumes toggle behavior based on majority evidence.  

**Rule**:  
Before pressing a button, classify the inspection pair as:  
- **Direct** if the track exists.  
- **Disconnected** if the track does not exist.  
- **Indirect** only if other tracks create a path (not directly modified by the button).  

**Example**:  
- Pressing K2 (CD) when CD is absent (disconnected) adds it.  
- Pressing K2 (CD) when CD is present (direct) removes it.  

**Citation**: Trajectory H07 demonstrates toggle behavior in steps 2, 3, 5, 7, and 6, supporting the skill. Step 1's inconsistency remains untested.

[reuse skill: toggle-track-between-stations | when: button press | provides: track state modification]
