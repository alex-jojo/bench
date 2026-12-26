---
name: dependency-fp06-r03
description: |
  Provisional Skill: **Build Floor Slabs for Complete Model Delivery**
---

### Provisional Skill: **Build Floor Slabs for Complete Model Delivery**

**Observations from Trajectory R03**  
- The work order required a `complete_model` combining **room floors** and **walls with door openings**.  
- The trajectory executed wall-related steps (`extract_wall_axes`, `extrude_walls`, `cut_openings`) but **never invoked `build_floor_slabs`**.  
- At publication, the inventory included `walls_with_openings` but **not `floor_slabs`**, and the deliverable was rejected (`publication_rejected`).  

**Supported Rule**  
- To satisfy a `complete_model` target requiring **room floors**, the `build_floor_slabs` operation must be completed **before submission**.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled out**: The deliverable cannot be accepted without `floor_slabs` (evidenced by R03’s rejection despite walls being complete).  
- **Untested**: Whether alternative outputs (e.g., reusing `assembled_plan` for floors) could fulfill the requirement—this trajectory did not explore such paths.  

**Applicability**  
- This rule applies when the target explicitly requires **room floors** (as in this case). If the target were walls-only, `build_floor_slabs` might be unnecessary.  

**Unresolved Cases**  
- No evidence confirms whether `floor_slabs` is always required for `complete_model` (single example cannot establish an "always" rule). Alternative workflows (e.g., deriving floors from `assembled_plan`) remain untested.  

Cite: Trajectory R03 (steps 1–8, outcome `task_success: false`).

# Build Floor Slabs for Complete Model Delivery

## Purpose
Generate room floor slabs as part of a complete model delivery, ensuring both floors and walls are present in the final inventory.

## When to Use
When the target deliverable explicitly requires **room floors** alongside walls with door openings (e.g., `complete_model`).

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)
- `wall_network` (from wall-axis-network-construction)

## Workflow
1. [reuse skill: wall-axis-network-construction | when: preparing wall network | provides: connected wall topology]
2. Generate full-height wall solids using `extrude_walls`
3. Cut scheduled openings in wall solids using `cut_openings`
4. Build room floor slabs using `build_floor_slabs`

## Verification
Confirm both `floor_slabs` and `walls_with_openings` are present in inventory before submission.

## Constraints / Guardrails
- Cannot be repeated once completed (single-use processing)
- Requires valid `assembled_plan` with calibrated geometry
- Must precede submission for `complete_model` deliverables
- `build_floor_slabs` must be explicitly executed to satisfy deliverable requirements

## Output
`floor_slabs` (room floor geometry) and `walls_with_openings` (final wall assembly)
