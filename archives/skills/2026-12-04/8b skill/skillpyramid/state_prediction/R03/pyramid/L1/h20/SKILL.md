---
name: state-prediction-r03-h20
description: |
  Evaluates station relationships after applying track-toggle-mechanism to inspection-pair tracks
---

### Skill: Station Relationship Evaluation

**Purpose**  
Determines direct/indirect/disconnected classifications for inspection-pair stations after applying track-toggle-mechanism.

**When to Use**  
- After a button press on K1/K2/K3 to assess how track toggles affect station connectivity.  
- When evaluating classification outcomes based on updated track states.  

**Inputs / Expected Context**  
- Button press action (K1, K2, or K3).  
- Current track state (presence/absence of AB, CD, BE).  
- Initial station relationships from the map state.  

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: button press on K1/K2/K3 | provides: deterministic track toggle for inspection-pair]  
   - Toggle the track assigned to the pressed button (AB for K1, CD for K2, BE for K3).  
2. Analyze updated track state to classify station pairs:  
   - **Direct**: Track exists between stations.  
   - **Indirect**: Stations connected via other tracks.  
   - **Disconnected**: No path exists between stations.  
3. Validate classifications against initial map state and button press effects.  

**Verification**  
- Confirm the track toggle operation was applied correctly.  
- Ensure classifications align with updated connectivity patterns.  
- Check for unintended track modifications outside inspection_pairs.  

**Constraints / Guardrails**  
- Relies on track-toggle-mechanism to ensure deterministic track changes.  
- Assumes initial map state is accurate for baseline comparisons.  
- Does not account for off-target toggles; classifications depend on actual post-toggle connectivity.  

**Output**  
- Classification (direct/indirect/disconnected) for each inspection-pair station.  
- Updated track state after the toggle operation.
