---
name: dependency-fp05-r03
description: |
  Provisional Skill: **Build Floor Slabs Before Publishing**
---

### Provisional Skill: **Build Floor Slabs Before Publishing**

**Supported Rules & Observations:**  
- **Necessity of `floor_slabs`:** The trajectory shows that the `publish` action failed despite completing wall-related steps (`walls_with_openings`, `wall_solids`, etc.). The required deliverable (`complete_model`) likely demands both structural walls and floors. Since `floor_slabs` were never produced in the inventory (starting_stock did not include them, and no `build_floor_slabs` action was taken), the missing output directly correlates with the rejected publication.  
- **Dependency Chain:** The steps executed (`weld_endpoints`, `extrude_walls`, `cut_openings`) depend on prior wall network construction but do not address floor generation. The task’s target ("room floors and walls") explicitly requires floors, which were unaddressed here.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) or assembling a metric mosaic (`calibrate_mosaic`) is not required for this deliverable, as their outputs (`east_metric`, `west_metric`, `assembled_plan`) were already present in the starting_stock and did not affect the publication outcome.  
- **Untested:** Whether `metric_mosaic` or other calibration steps are indirectly required for `complete_model` remains unproven. This trajectory does not confirm their necessity or exclusion.  

**Applicability:**  
This rule applies to tasks requiring both structural walls and floors. Future steps must include `build_floor_slabs` before `publish`, as evidenced by the failure here. Alternative explanations (e.g., missing `room_boundaries`) are not ruled out but are unrelated to the explicit floor requirement.  

**Cited Trajectory:** R03 (failed publication due to missing `floor_slabs`).

# Build Floor Slabs Before Publishing

## Purpose
Ensure `floor_slabs` are generated before attempting to publish the complete model, as their absence caused prior publication failures.

## When to Use
When preparing to publish a deliverable requiring both structural walls and floors (e.g., `complete_model`). Required after wall network construction and before final output.

## Inputs / Expected Context
- [reuse skill: wall-network-construction | when: wall geometry is ready | provides: connected wall framework]
- `assembled_plan` (from stitch_sheets, if needed for context)

## Workflow
1. [reuse skill: wall-network-construction | when: wall geometry is ready | provides: connected wall framework]
2. Build the room floor slabs using `build_floor_slabs` → produces `floor_slabs`

## Verification
Confirm `floor_slabs` is present in available_outputs and validated as a continuous structural layer. Ensure `wall_network` is already confirmed from prior reuse.

## Constraints / Guardrails
- Must follow `wall-network-construction` → `build_floor_slabs` order; reversing may produce invalid geometry.
- Cannot reuse incomplete or unvalidated `wall_network` inputs.
- Output is irreversibly consumed by downstream operations like `publish`.

## Output
`floor_slabs` - A topologically connected representation of all floor elements in the plan, required for complete_model deliverables.
