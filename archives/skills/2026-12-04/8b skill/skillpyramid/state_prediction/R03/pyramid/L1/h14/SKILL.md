---
name: state-prediction-r03-h14
description: |
  Evaluates station connectivity classifications after button press using track toggle mechanism
---

### Skill: Button Press Connectivity Analysis

**Purpose**  
Determines the connectivity classification (direct/indirect/disconnected) between station pairs after applying track toggle operations from button presses.

**When to Use**  
- After a button press (K1, K2, or K3) to assess how the toggled track affects station connectivity.  
- When evaluating the impact of track additions/removals on route availability between station pairs.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current track state (presence/absence of AB, CD, BE).  
- The inspection_pairs mapping (K1: AB, K2: CD, K3: BE).  

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: button press | provides: track toggle]  
   - Toggle the track assigned to the pressed button (AB for K1, CD for K2, BE for K3).  
2. Analyze the updated track state to classify the station pair:  
   - **Direct**: Track exists and connects the pair.  
   - **Indirect**: No direct track, but paths exist through other stations.  
   - **Disconnected**: No route connects the pair.  
3. Document discrepancies where button presses affect tracks outside the inspection pair (e.g., K1 affecting AD, K3 affecting BC).  

**Verification**  
- Confirm the toggle operation was applied to the correct track via `track-toggle-mechanism`.  
- Validate connectivity classification matches the updated map state.  
- Note any anomalies where button presses alter tracks outside the inspection pair.  

**Constraints / Guardrails**  
- Relies on `track-toggle-mechanism` for deterministic track state updates.  
- Does not handle indirect path calculations; assumes map state is fully known.  
- Cannot resolve conflicts where button presses affect unassigned tracks.  

**Output**  
- Updated track state after toggle.  
- Connectivity classification (direct/indirect/disconnected) for the inspected pair.  
- Notes on unresolved anomalies (e.g., K1 affecting AD, K3 affecting BC).
