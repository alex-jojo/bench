---
name: dependency-fp05-r17
description: |
  Skill: Wall Openings Require Explicit Cutting with Wall Network Prerequisite
---

### Skill: Wall Openings Require Explicit Cutting with Wall Network Prerequisite  
**Applicability**: When the target deliverable is "walls_with_openings," the step `cut_openings` must be executed after wall footprints are built and the wall network is resolved via `construct-wall-network`.  

**Observations**:  
- In trajectory R17, the workflow reached `build_wall_footprints` (step 7) but skipped `cut_openings`, resulting in the absence of `walls_with_openings` in the inventory.  
- The final `publish` action failed because the required output was missing, confirming that `cut_openings` is a prerequisite for the deliverable.  

**Untested Possibility**:  
- Could `walls_with_openings` be derived from earlier outputs like `wall_solids` or `wall_network` without explicitly cutting openings?  
- **Evidence Rules Out**: The trajectory’s failure confirms that `cut_openings` is necessary, as no prior step produces the required output.  

**Alternative Explanations**:  
- If `wall_solids` or `door_positions` were available, could they substitute for `cut_openings`?  
- **Preserved**: The tools’ definitions specify that only `cut_openings` produces `walls_with_openings`, so alternative paths are invalid.  

**Rule**:  
If `build_wall_footprints` is completed but `walls_with_openings` is not in the inventory, the missing step is `cut_openings` **after** ensuring the wall network is resolved via `construct-wall-network`. This applies unless the deliverable explicitly permits skipping openings (not the case here).  

**Citation**: Trajectory R17 (FP05) demonstrates the necessity of `cut_openings` for successful publication.
