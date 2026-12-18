---
name: state-prediction-r03-h08
description: |
  Classifies track relationships using track presence checks to determine direct/indirect/disconnected states.
---

### Skill: Track Relationship Classification Based on Inspection Pairs

#### **Supported Rules**  
1. **Direct Connection**: A track exists directly between the two stations in the inspection pair.  
2. **Indirect Connection**: No direct track exists, but the stations are connected via other stations.  
3. **Disconnected**: No route (direct or indirect) connects the stations.  

#### **Applicability**  
- **Inspection Pair Analysis**: For each button press, evaluate the pre-press track state to determine the relationship between the stations in the inspection pair.  
- **Button Effects**: The button's action (add/remove) depends on the current state and the inspection pair, but the relationship classification is determined solely by the track map.  

#### **Workflow**  
1. [reuse skill: track-presence-check | when: inspecting track presence | provides: direct connection confirmation]  
2. If direct track exists → **Direct** relationship.  
3. If absent:  
   a. Check for indirect paths via other tracks.  
   b. If indirect paths exist → **Indirect** relationship.  
   c. If no paths exist → **Disconnected** relationship.  

#### **Verification**  
- Confirm direct track presence via `track-presence-check`.  
- Validate indirect paths using the current track configuration.  

#### **Constraints / Guardrails**  
- Relies on `track-presence-check` for direct track detection.  
- Assumes the map state is accurate and up-to-date.  
- Indirect path analysis remains local to this skill.  

#### **Output**  
- **Direct**: Track exists (e.g., AB is present).  
- **Indirect**: Track absent but connected via other tracks (e.g., AB absent but A→D→B exists).  
- **Disconnected**: Track absent and no alternative paths exist.
