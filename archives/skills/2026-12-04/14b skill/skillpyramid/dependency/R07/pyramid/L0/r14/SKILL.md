---
name: dependency-r07-r14
description: |
  Provisional Skill: Avoid Reusing Pre-Attached Dictionary
---

### Provisional Skill: Avoid Reusing Pre-Attached Dictionary

**Supported Rule**:  
If the `dictionary_attached` output is already present in `starting_stock`, applying `load_dictionary` will void the candidate and end the order. This is confirmed by trajectory **R14**, where step 4's `load_dictionary` attempt triggered irreversible failure despite prior inspection showing `dictionary_attached` was available.

**Applicability**:  
Before invoking `load_dictionary`, inspect `available_outputs` to confirm absence of `dictionary_attached`. This prevents wasting work units on redundant operations that trigger voiding.

**Unresolved Cases**:  
- Whether other tools (e.g., `index_accounts`, `map_lines`) can be safely reused if their outputs are already present in `starting_stock` remains untested.  
- The trajectory does not clarify if `dictionary_attached` was explicitly part of `starting_stock` or implicitly derived from it.

**Observations**:  
- Trajectory **R14** shows `dictionary_attached` was in `starting_stock` (initial state), yet `load_dictionary` was called, leading to voiding.  
- The required output `source_rows` was never generated, indicating incomplete processing.  

**Alternative Explanations**:  
- The `load_dictionary` step might have been intended to update the dictionary, but the tool's description implies it only attaches a supplied dictionary, not updates.  
- The failure might have been avoidable by skipping `load_dictionary` and proceeding to `map_lines` or `expand_store` directly.  

**Preserved Dependency**:  
Publication requires `source_rows`, which depends on `mapped_rows` (produced by `map_lines`). However, this dependency was never validated in the trajectory.
