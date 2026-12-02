---
name: state-prediction-r03-h08
description: |
  Analyzes button effects on track connectivity using atomic toggle operations
---

### Skill: Button Effects and Track Relationships

**Purpose**  
Analyzes how button presses modify track states and affect connectivity classifications (direct/indirect/disconnected) by leveraging atomic toggle operations.

**When to Use**  
- When evaluating the impact of button presses (K1, K2, K3) on track states and connectivity.  
- Before determining classification outcomes for station pairs.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current track state (presence/absence of AB, CD, BE).  
- The inspection_pairs mapping (K1: AB, K2: CD, K3: BE).  

**Workflow**  
1. Identify the button press and its assigned track via `inspection_pairs`.  
2. [reuse skill: track-toggle-mechanism | when: button press | provides: deterministic track toggle]  
3. After toggling, evaluate connectivity classification based on updated track state:  
   - **Direct**: Track exists between stations.  
   - **Indirect**: Stations connected via other tracks.  
   - **Disconnected**: No route exists between stations.  

**Verification**  
- Confirm the track's presence/absence has flipped after the button press.  
- Validate connectivity classification matches the updated map state.  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified.  
- Classification logic must be applied externally after toggle.  
- Does not handle edge cases like indirect route creation or unlisted tracks.  

**Output**  
- Updated track state after toggle.  
- Connectivity classification (direct/indirect/disconnected) for the pressed button's pair.
