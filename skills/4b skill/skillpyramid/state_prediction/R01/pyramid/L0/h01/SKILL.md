---
name: state-prediction-r01-h01
description: |
  **Skill Output:**
---

**Skill Output:**  
The button `K3` (pair BE) removes the direct track BE when it is present. The button `K2` (pair CD) adds the track CD when C and D are indirectly connected via other tracks. The button `K1` (pair AB) removes the direct track AB when it is present. These rules are derived from the trajectory `H01`, where:  
- Pressing `K3` removes BE (direct → remove).  
- Pressing `K2` adds CD (indirect → add).  
- Pressing `K1` removes AB (direct → remove).  

**Rules Supported:**  
- `K3` removes BE if direct (pre-press relationship: direct).  
- `K2` adds CD if indirect (pre-press relationship: indirect).  
- `K1` removes AB if direct (pre-press relationship: direct).  

**Unresolved Cases:**  
- If a pair is **disconnected** (no route exists), the action's effect is untested. The trajectory does not include such a scenario, so no rule can be inferred.  

**Evidence:**  
- Trajectory `H01` confirms that removing BE (K3) and AB (K1) when direct, and adding CD (K2) when indirect, achieves the goal.  
- The terminal reward of `1` validates that these edits led to the goal within the budget.  

**Note:** The rules apply strictly to the observed states in `H01`. Other scenarios (e.g., disconnected pairs) require further testing.
