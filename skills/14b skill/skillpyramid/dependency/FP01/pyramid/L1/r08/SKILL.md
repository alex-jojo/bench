---
name: dependency-fp01-r08
description: |
  Provisional Skill: Assemble Complete Floor-Plan Model
---

### Provisional Skill: Assemble Complete Floor-Plan Model

**Supported Rules**  
1. **Required Output Dependency**: The `complete_model` deliverable requires both `floor_slabs` (built via `build_floor_slabs`) and `walls_with_openings` (derived from `extrude_walls` → `wall_solids` → `cut_openings`).  
   - *Observation*: Trajectory R08 failed submission despite `floor_slabs` being present, indicating `walls_with_openings` were missing.  
   - *Applicability*: Confirmed by the rejection of `publish` when `walls_with_openings` were not in the inventory.  

2. **Processing Order Constraint**: `resolve_door_positions` (producing `door_positions`) must precede `cut_openings` to align openings with wall solids.  
   - *Observation*: `door_positions` were generated (step 5), but `cut_openings` was never executed.  
   - *Applicability*: `cut_openings` depends on `door_positions` and `wall_solids`, both of which were unproduced in R08.  

**Unresolved Cases**  
- **Alternative Paths**: Could `walls_with_openings` be derived without `extrude_walls`? Untested; the trajectory does not explore this.  
- **Resource Limits**: Whether `work_units` or `remaining_calls` could block `extrude_walls`/`cut_openings` is unconfirmed here.  

**Evidence-Ruled-Out Possibilities**  
- **Omission of Wall Processing**: The trajectory establishes that omitting `extrude_walls` and `cut_openings` definitively prevents `walls_with_openings`, which is critical for `complete_model`.  

**Cited Trajectory**  
- R08: Submission failed due to missing `walls_with_openings`, despite completing `floor_slabs` and `door_positions`.  

**Actionable Insight**  
To achieve `complete_model`, prioritize:  
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]  
2. `build_floor_slabs` (to generate `floor_slabs`)  
3. `extrude_walls` (to generate `wall_solids`)  
4. `resolve_door_positions` (to generate `door_positions`)  
5. `cut_openings` (using `door_positions` and `wall_solids` to produce `walls_with_openings`)  
6. Final `publish` only when both `floor_slabs` and `walls_with_openings` are confirmed.

---

### Assemble Complete Floor-Plan Model

## Purpose
Generate a complete floor-plan model by integrating foundational plan data with task-specific construction operations

## When to Use
When assembling a floor-plan model that requires both structural elements (floor slabs, walls) and spatial relationships (room boundaries, axes)

## Inputs / Expected Context
- Starting stock with at least one calibrated fragment (east_metric/west_metric)
- Unassembled drawing fragments (source_sheets)
- No prior wall network or room boundaries
- Availability of `build_floor_slabs`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` tools

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Execute `build_floor_slabs` to produce `floor_slabs`
3. Run `extrude_walls` to generate `wall_solids`
4. Apply `resolve_door_positions` to determine `door_positions`
5. Use `cut_openings` with `door_positions` and `wall_solids` to create `walls_with_openings`
6. Submit via `publish` only when both `floor_slabs` and `walls_with_openings` are confirmed in inventory

## Verification
Confirm presence of:
- `floor_slabs` (from `build_floor_slabs`)
- `walls_with_openings` (from `cut_openings`)

## Constraints / Guardrails
- Requires successful completion of `plan-preparation-workflow` before proceeding
- `cut_openings` must follow `resolve_door_positions` and `extrude_walls`
- Fails if `floor_slabs` or `walls_with_openings` are missing at submission
- Cannot be reused if `complete_model` has already been generated

## Output
Complete floor-plan model (`complete_model`) containing:
- Structural components: `floor_slabs`, `walls_with_openings`
- Spatial relationships: `assembled_plan`, `split_axes`, `wall_network`, `room_boundaries`
