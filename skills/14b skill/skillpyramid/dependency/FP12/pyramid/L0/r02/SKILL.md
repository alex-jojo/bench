---
name: dependency-fp12-r02
description: |
  Provisional Skill: **Cut Openings in Wall Solids to Achieve Deliverable**
---

### Provisional Skill: **Cut Openings in Wall Solids to Achieve Deliverable**

**Supported Rule**:  
To deliver `walls_with_openings`, the `cut_openings` tool must be executed **after** `extrude_walls` (producing `wall_solids`) and `resolve_door_positions` (producing `door_positions`). This step is required to finalize the wall model with openings.

**Applicability**:  
- Observed in trajectory **R02**: The agent completed `extrude_walls` (step 6) and `resolve_door_positions` (step 7) but **did not invoke `cut_openings`**, leading to a failed publication.  
- The `walls_with_openings` output was never generated, confirming that `cut_openings` is a missing dependency for the deliverable.  

**Unresolved Cases**:  
- Alternative explanations (e.g., `cut_openings` being redundant or optional) are **ruled out** by the rejected publication, which implies the required output was absent.  
- No evidence suggests `cut_openings` was previously executed or that `walls_with_openings` was already in the inventory.  

**Actionable Insight**:  
Always check for `cut_openings` as a mandatory step when the deliverable is `walls_with_openings`. This trajectory confirms that skipping it results in failure, even if prior steps are correct.
