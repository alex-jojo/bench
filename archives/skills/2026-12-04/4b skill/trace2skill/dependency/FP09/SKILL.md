---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Sequence
1. Calibrate east/west fragments first (produce east_metric/west_metric)
2. Stitch sheets to create assembled_plan
3. Extract wall_axes and split_intersections
4. Weld endpoints into wall_network
5. Trace rooms before building floor_slabs
6. Extrude walls on wall_network
7. Resolve door positions before cutting openings
8. Use split_axes and wall_solids for efficient processing

### Dependency Management
- Always check available_outputs before processing
- Reuse wall_axes, split_axes, and assembled_plan when available
- Avoid redundant operations on already completed steps

### Validation Checks
Before publishing:
- Confirm door_positions exists
- Verify wall_solids and walls_with_openings are complete
- Ensure metric_mosaic is assembled from east/west metrics

### Verification Checklist
- [ ] Assembled_plan is available
- [ ] Wall_solids and walls_with_openings are complete
- [ ] Complete_model artifacts are fully realized

### Best Practices
- Use `inspect` to validate inventory state
- Follow dependency order to prevent out-of-sequence processing

### Key principles
- Reuse starting stock (e.g., `assembled_plan`, `wall_network`) to avoid redundant processing
- Process in sequential order: floor_slabs → wall_footprints → wall_solids → walls_with_openings → final assembly
- Verify all required outputs exist in confirmed inventory before submission

### Step-by-step workflow
1. Start with available starting stock (e.g., `assembled_plan`, `wall_network`)
2. Process foundational elements: `build_floor_slabs`, `build_wall_footprints`
3. Generate wall structures: `extrude_walls`, `cut_openings`
4. Resolve door positions: `resolve_door_positions`
5. Final assembly: `stitch_sheets`, `publish`

### Pre-Submission Checks
- Always inspect available_outputs before publishing
- Verify all required artifacts (e.g. walls_with_openings) are explicitly generated through their required tool
- Confirm no required processing steps were skipped

### Artifact Tracking
- Maintain a checklist of required outputs and their generating tools
- Use the inspect tool to confirm each required output is present in the inventory
- Never assume intermediate artifacts will fulfill deliverable requirements

Link references/workflow-patterns.md for detailed step sequencing and dependency validation.
