---
name: state-prediction-r12-h12
description: |
  Skill: Button Press Toggles Direct Connection Between Inspection Pair using Track Relationship Checker
---

### Skill: Button Press Toggles Direct Connection Between Inspection Pair

**Supported Rule**:  
Pressing a button associated with an inspection pair (e.g., `K1` for `AB`, `K2` for `CD`, `K3` for `BE`) **toggles the direct track** between the two stations in the pair. If the track exists before the press, it is removed; if absent, it is added. This effect is isolated to the pair and does not alter other tracks.  

**Applicability**:  
This rule applies to all button presses in the instance. For example:  
- In trajectory `H12`, pressing `K1` (AB) added AB in step 2 (from disconnected to direct) and removed it in step 6 (from direct to disconnected).  
- Pressing `K2` (CD) toggles CD, removing it in step 1 and adding it in step 3 (though the after state in step 3 is inconsistent with this).  
- Pressing `K3` (BE) toggles BE, which is critical for connecting B to E in the goal state.  

**Unresolved Cases**:  
- **Indirect Connections**: The skill does not address how indirect routes (e.g., via other stations) are formed or affected. For instance, if `K1` is pressed to add AB, this may enable indirect connections between other pairs (e.g., A to E via AD and AE).  
- **Multiple Track Changes**: The rule assumes only the inspection pair is modified. However, the trajectory `H12` shows steps where other tracks (e.g., AC) are removed without explicit button presses, suggesting possible unaccounted interactions.  

**Workflow**:  
1. [reuse skill: track-relationship-checker | when: checking relationship | provides: station relationship]  
2. If the direct track exists → remove it; else → add it.  
3. Update the map state with the toggled track.  

**Verification**:  
- Confirm the classification matches the current map state and inspection pair.  
- Validate that indirect paths are evaluated through all possible intermediate stations.  

**Constraints / Guardrails**:  
- Assumes tracks are undirected (AB = BA).  
- Does not account for button press effects—only evaluates the current map state.  
- Requires a complete and accurate map state for reliable classification.  

**Output**:  
- Updated map state with the toggled track between the inspection pair.
