---
name: state-prediction-r03-h06
description: |
  Skill: Button Press Effects on Station Relationships
---

### Skill: Button Press Effects on Station Relationships

**Purpose**  
Analyzes how button presses alter track states and classify station relationships based on updated connectivity.

**When to Use**  
- When evaluating the impact of a button press (K1, K2, or K3) on station connectivity.  
- Before determining relationship classification (direct/indirect/disconnected) after track modifications.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current map state (presence/absence of tracks).  
- The goal tracks (AC, AE, BD, DE) for alignment verification.  

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: button press | provides: deterministic track toggle]  
2. After toggling the assigned track (AB, CD, or BE), evaluate connectivity classification:  
   - **Direct**: Track exists between the pair.  
   - **Indirect**: No direct track, but connected via other stations.  
   - **Disconnected**: No route exists between the pair.  
3. Compare the updated map state to the goal tracks (AC, AE, BD, DE) to determine progress toward the objective.  

**Verification**  
- Confirm the toggle operation was applied to the correct track (AB, CD, or BE).  
- Validate that classification logic aligns with the updated map state.  
- Ensure goal tracks (AC, AE, BD, DE) are accounted for in progress assessment.  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified.  
- Classification depends on the full map state, including indirect paths.  
- Does not handle inconsistencies in trajectory data (e.g., unintended track removals).  

**Output**  
- Updated track state after the toggle operation.  
- Classification of the inspected pair (direct/indirect/disconnected).  
- Progress status relative to the goal tracks (AC, AE, BD, DE).
