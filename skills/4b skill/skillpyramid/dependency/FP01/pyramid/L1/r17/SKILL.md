---
name: dependency-fp01-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output `walls_with_openings` was not generated because the `cut_openings` tool was never executed in the trajectory. The sequence of steps (calibrate west sheet, stitch sheets, extract wall axes, split intersections) produced intermediate outputs like `assembled_plan`, `split_axes`, and `wall_axes`, but none of these directly lead to `walls_with_openings` without the critical `cut_openings` operation.  

**Observations:**  
- The final `publish` action was **rejected** because `walls_with_openings` was missing from the inventory.  
- The `cut_openings` tool, which produces `walls_with_openings`, was not called in the trajectory.  
- Available outputs after the last step included `assembled_plan`, `split_axes`, and `wall_axes`, but not the required `walls_with_openings`.  

**Untested Possibility vs. Evidence:**  
- **Untested possibility:** Perhaps `walls_with_openings` could be derived indirectly from other outputs (e.g., `assembled_plan` and `split_axes`). However, the tools and rules explicitly require `cut_openings` to generate this output, and no such derivation is documented in the trajectory.  
- **Evidence rules out:** Alternative paths (e.g., reusing `wall_axes` or `split_axes` without `cut_openings`) are invalid under the public task context, as processing is single-use and dependencies must be explicitly called.  

**Unresolved Case:**  
The trajectory omitted the critical `cut_openings` step, which is necessary to fulfill the work order’s requirement. Without this step, the required output cannot be generated, even if intermediate outputs are present. Future tasks must ensure all required tools are called to produce the target output.

# Wall Modification Proxy

## Purpose
Provide a reusable capability to modify walls, resolve openings, and create floor slabs in a coordinated workflow by delegating to the canonical wall modification skill.

## When to Use
When adjusting wall structures, positioning openings, or generating floor slabs as part of a larger architectural model, with the underlying process handled by the canonical skill.

## Inputs / Expected Context
- Wall axes and network definitions
- Room boundaries and floor plans
- Scheduled openings and door positions

## Workflow
[reuse skill: wall_modification | when: resolving door positions, cutting openings, building floor slabs | provides: modified walls with openings and floor slabs]

## Verification
Confirm that wall modifications, openings, and floor slabs are present in the inventory and align with the model's requirements, as confirmed by the canonical skill's output.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps.
- Requires valid wall axes, network, and room boundaries for accurate modifications.
- Must follow the sequence of resolving openings before cutting them.

## Output
Modified walls with scheduled openings and floor slabs, ready for final model integration.
