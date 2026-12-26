---
name: state-prediction-r11-h14
description: |
  Analyzes button press effects on track connectivity using reusable toggle operations
---

### Skill: Button Press Effects and Connectivity Classification

**Purpose**  
Determine connectivity states (direct/indirect/disconnected) between station pairs after a button press, using reusable track toggle operations.

**When to Use**  
- When analyzing track state changes caused by button presses.  
- When classifying connectivity based on inspection_pair assignments.  

**Inputs / Expected Context**  
- `inspection_pairs`: Mapping of buttons to station pairs (e.g., {"K1": "AB"}).  
- Current track state (presence/absence of tracks).  
- Button press action (single press).  

**Workflow**  
1. Identify the button press and its assigned station pair (e.g., K1 → AB).  
2. [reuse skill: toggle-track-between-stations | when: button press and inspection pair | provides: toggle track]  
3. Evaluate connectivity between the pair:  
   - If the track exists directly → **direct**.  
   - If no direct track but paths exist via other stations → **indirect**.  
   - If no path exists → **disconnected**.  
4. Document classification and track state changes.  

**Verification**  
- Confirm track state matches toggle logic.  
- Validate connectivity classification against current map.  

**Constraints / Guardrails**  
- Only the inspection_pair track is modified.  
- Connectivity classification must account for all existing tracks.  
- The same button always toggles the same track.  

**Output**  
- Updated track state with toggled track's presence/absence.  
- Classification of the inspection_pair as direct/indirect/disconnected.
