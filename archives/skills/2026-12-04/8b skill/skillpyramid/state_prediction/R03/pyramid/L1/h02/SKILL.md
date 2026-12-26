---
name: state-prediction-r03-h02
description: |
  Skill to toggle specified tracks (AB, CD, BE) via button presses and evaluate route connectivity classification (direct/indirect/disconnected) based on updated map state
---

### Skill: Button Press Effects and Route Connectivity

**Purpose**  
Toggles tracks assigned to button presses (K1/AB, K2/CD, K3/BE) and evaluates connectivity classification based on the resulting map state.

**When to Use**  
- When simulating button press effects on track connectivity.  
- Before determining route classification (direct/indirect/disconnected) for station pairs.  

**Inputs / Expected Context**  
- Button press action (K1, K2, or K3).  
- Current track state (presence/absence of AB, CD, BE).  

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: button press | provides: deterministic track toggle]  
2. After toggling the assigned track:  
   - If the pair has a direct track (AB, CD, BE), classify as **direct**.  
   - If connected via other tracks (e.g., A→B→C→D), classify as **indirect**.  
   - If no path exists, classify as **disconnected**.  

**Verification**  
- Confirm the toggle operation matches the inspection_pairs mapping.  
- Validate connectivity classification aligns with updated track state.  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified.  
- Classification logic assumes full knowledge of the map state.  

**Output**  
- Updated track state after toggle.  
- Connectivity classification (direct/indirect/disconnected) for the pair.
