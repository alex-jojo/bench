---
name: state-prediction-r11-h13
description: |
  Classifies station relationships after toggling tracks via shared operation
---

### Skill: Classify Station Relationships After Track Toggle

**Purpose**  
Classifies the relationship between stations as direct, indirect, or disconnected based on track states after a button press.

**When to Use**  
- When a button press (K1, K2, or K3) is applied to its assigned inspection pair (AB, CD, or BE).  
- After the track state has been modified by the toggle operation.  

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  

**Workflow**  
1. [reuse skill: toggle-track-between-stations | when: button press on inspection pair | provides: track toggle]  
2. After track modification:  
   - If the inspection pair track exists → **direct**  
   - Else, check for indirect paths via other stations → **indirect** or **disconnected**  

**Verification**  
- Confirm classification matches track state and connectivity.  
- Ensure no unintended track modifications occur.  

**Constraints / Guardrails**  
- Only the inspection pair track is modified by the toggle operation.  
- Indirect path logic must account for existing tracks.  
- Classification depends on post-toggle track state.  

**Output**  
- Relationship classification (direct/indirect/disconnected) for the inspection pair.
