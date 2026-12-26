---
name: track-toggle-and-connectivity-classification
description: |
  Determines station pair relationships before a button press by evaluating track presence and indirect connectivity.
---

### Skill: Track Toggle and Connectivity Classification  
**Purpose**  
Classify station pairs as direct, indirect, or disconnected based on track presence and existing routes before a button press.  

**When to Use**  
- Before pressing a button to evaluate the relationship of its assigned station pair.  
- When determining the effect of a toggle on connectivity.  

**Inputs / Expected Context**  
- Current track map state (presence/absence of tracks).  
- Inspection pair assigned to the button (e.g., AB for K1).  

**Workflow**  
1. **Check Track Presence**:  
   - If the direct track between the pair exists → **direct**.  
   - If the direct track is absent, proceed to step 2.  
2. **Evaluate Indirect Connectivity**:  
   - If an indirect path exists via other tracks → **indirect**.  
   - If no indirect path exists → **disconnected**.  

**Verification**  
- Confirm classification matches the track state and network connectivity before the toggle.  
- Validate against trajectory examples (e.g., AB being indirect via AE-BE before K1 press).  

**Constraints / Guardrails**  
- Only the button’s assigned track is toggled; other tracks remain unchanged.  
- Indirect paths are determined by the current map state, not future changes.  
- A direct track overrides indirect connectivity in classification.  

**Output**  
- **Direct**: Track exists between stations.  
- **Indirect**: No direct track, but stations are connected via other tracks.  
- **Disconnected**: No direct or indirect path exists.
