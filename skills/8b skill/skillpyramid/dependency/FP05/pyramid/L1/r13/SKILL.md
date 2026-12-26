---
name: dependency-fp05-r13
description: |
  Skill: Floor Slab Construction Dependency
---

### Skill: Floor Slab Construction Dependency  
**Rule:** To satisfy the target deliverable (`floor_slabs`), the `build_floor_slabs` tool must be executed **after** `stitch_sheets` and a completed wall network to ensure structural geometry is resolved.  
**Applicability:** This rule applies when the required output `floor_slabs` is missing from the inventory, and the trajectory includes `stitch_sheets` but not `build_floor_slabs` or a valid wall network.  
**Unresolved Case:** The trajectory in **R13** failed because `build_floor_slabs` was omitted, leading to publication rejection. This confirms the necessity of `build_floor_slabs` in this context.  
**Alternative Explanation:** If `floor_slabs` were already present in `starting_stock`, this rule would not apply. However, the evidence here rules out such a scenario, as `starting_stock` only includes `source_sheets` and `west_metric`.  
**Citation:** Trajectory R13 (step 4) shows publication rejection due to absence of `floor_slabs`, confirming the necessity of `build_floor_slabs` in this context.

[reuse skill: construct-wall-network | when: wall network required | provides: wall network]

### Skill: Floor Slab Construction Dependency  
**Purpose**  
Ensure floor slabs are constructed only after structural wall geometry is resolved via a validated wall network.  

**When to Use**  
This skill is required when the inventory lacks `floor_slabs` and the workflow depends on resolved wall geometry from a completed wall network.  

**Inputs / Expected Context**  
- `assembled_plan` (from stitched sheets)  
- `wall_network` (from wall network construction)  

**Workflow**  
1. **Validate Wall Network**: Confirm `wall_network` exists via reuse of `construct-wall-network` (which ensures `extract_wall_axes`, `split_intersections`, and `weld_endpoints` have executed).  
2. **Construct Floor Slabs**: Execute `build_floor_slabs` using the resolved wall network to generate `floor_slabs`.  

**Verification**  
Confirm the presence of `floor_slabs` in the inventory after execution. This output is critical for deliverable acceptance.  

**Constraints / Guardrails**  
- Requires `assembled_plan` and a completed `wall_network` as prerequisites.  
- Cannot reuse completed steps (e.g., `build_floor_slabs` cannot be rerun).  
- Fails if `wall_network` is missing or incomplete.  

**Output**  
- `floor_slabs`: Constructed floor slabs based on resolved wall geometry.
