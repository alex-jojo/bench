---
name: construct-wall-network
description: |
  Builds a wall network by extracting wall axes, splitting intersections, and welding endpoints.
---

### Skill: Wall Network Construction  
**Purpose**  
Construct a fully resolved wall network by sequentially extracting wall axes, splitting intersections, and welding endpoints to form a coherent structural framework.  

**When to Use**  
This skill is required when the inventory lacks a `wall_network` and the workflow depends on resolving wall geometry for subsequent operations like door positioning or floor slab construction.  

**Inputs / Expected Context**  
- `assembled_plan` (from stitched sheets)  
- `wall_axes` (from extracted wall axes)  
- `split_axes` (from split intersections)  

**Workflow**  
1. **Extract Wall Axes**: Use `extract_wall_axes` to generate `wall_axes` from the assembled plan.  
2. **Split Intersections**: Apply `split_intersections` to `wall_axes` to produce `split_axes`, resolving junctions.  
3. **Weld Endpoints**: Execute `weld_endpoints` on `split_axes` to create a unified `wall_network`.  

**Verification**  
Confirm the presence of `wall_network` in the inventory after execution. This output is critical for resolving door positions, cutting openings, and constructing floor slabs.  

**Constraints / Guardrails**  
- Requires `assembled_plan` as a prerequisite.  
- Cannot reuse completed steps (e.g., `split_intersections` or `weld_endpoints` cannot be rerun).  
- Fails if any intermediate output (`wall_axes`, `split_axes`) is missing.  

**Output**  
- `wall_network`: A fully connected wall network ready for downstream operations.
