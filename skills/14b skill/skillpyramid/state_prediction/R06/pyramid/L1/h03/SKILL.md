---
name: state-prediction-r06-h03
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationships
---

### Skill: Button Action Rules Based on Inspection Pair Relationships

**Observed Rules:**
- **K1 (AB):**  
  - *If A and B are disconnected* (no direct or indirect path), **add AB**.  
  - Observed in **H03 step 3** (before: no AB, after: added AB).

- **K3 (BE):**  
  - [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]

- **K2 (CD):**  
  - *If C and D are indirectly connected* (via A), **remove AC**.  
    - Observed in **H03 step 1** (before: AC present, after: removed AC).  
  - *If C and D are disconnected* (no path), **add DE**.  
    - Observed in **H03 step 5** (before: no DE, after: added DE).

**Unresolved Cases:**  
- The rules for K2 involve edits to tracks not directly tied to their inspection pairs (e.g., K2 removes AC). This suggests the edit targets may depend on the current map state, not just the inspection pair.  
- No evidence confirms these rules apply universally (e.g., K2 might remove other tracks in different states).  

**Applicability:**  
- Rules apply only to the observed relationships and trajectories.  
- Trajectory **H03** establishes these patterns, but untested scenarios (e.g., K2 on a different disconnected state) remain uncertain.

## Workflow
1. For K1 (AB inspection pair):  
   - Check if A and B are disconnected (no direct or indirect path).  
   - If yes, add AB track.  

2. For K3 (BE inspection pair):  
   - [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]  

3. For K2 (CD inspection pair):  
   - If C and D are indirectly connected (via A), remove AC track.  
   - If C and D are disconnected (no path), add DE track.  

## Verification
- Direct relationship (B-E): BE track is removed from the map.  
- Indirect relationship (B-E): BE track is added to the map.  
- Disconnected relationship (B-E): A track connected to B or E is removed from the map.  
- K2 actions: AC removed when C-D are indirectly connected; DE added when C-D are disconnected.  

## Constraints / Guardrails
- Only applies to K1, K2, K3 button presses and their respective inspection pairs.  
- Relationship status must be determined before button press.  
- Edits for K2 may target tracks not directly tied to CD (e.g., AC, DE).  
- Rules are validated only for observed states in H03 trajectory.
