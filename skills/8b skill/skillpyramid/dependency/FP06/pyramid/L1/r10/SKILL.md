---
name: dependency-fp06-r10
description: |
  Provisional Skill: Floor-Plan Completion Sequence with Reused Wall Preparation
---

### Provisional Skill: Floor-Plan Completion Sequence with Reused Wall Preparation  
**Applicability:** When starting stock includes `assembled_plan`, `metric_mosaic`, and the foundational wall preparation sequence is available, the sequence `wall-preparation-sequence → trace_rooms → build_floor_slabs → publish` reliably produces a valid `complete_model`.  

**Observations:**  
- The trajectory (R10) confirms that reusing `wall-preparation-sequence` provides `walls_with_openings` and `wall_network`, which are prerequisites for `trace_rooms` to identify `room_boundaries`.  
- `build_floor_slabs` requires no prior dependencies beyond the starting stock, but its execution here aligns with the target deliverable of "room floors and walls."  
- The final `publish` succeeds only after all required outputs (including `floor_slabs`, `walls_with_openings`, and `room_boundaries`) are in the inventory.  

**Untested Possibilities:**  
- Alternative orderings (e.g., `trace_rooms` before `cut_openings`) might work if door positions are not required for room tracing.  
- The absence of `calibrate_east_sheet`/`calibrate_west_sheet` in the trajectory suggests their outputs (`east_metric`, `west_metric`) are not critical for this instance’s workflow.  

**Evidence Rules Out:**  
- Repeating steps (e.g., `resolve_door_positions` again) would void the candidate, as confirmed by the irreversible failure rule.  
- Missing inputs (e.g., `wall_solids` absent) would prevent `cut_openings` from completing, as seen in the trajectory’s dependency chain.  

**Limitation:** This sequence is validated for FP06 but cannot be generalized as an "always" rule. Other instances may require calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) or different processing orders.

## Workflow
1. **Reuse Wall Preparation**: [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` are available | provides: `walls_with_openings`, `wall_network`, `wall_footprints`, `wall_solids`, `door_positions`]  
2. **Trace Rooms**: Use `trace_rooms` to identify `room_boundaries`.  
3. **Build Floor Slabs**: Execute `build_floor_slabs` to generate floor slabs.  
4. **Publish**: Finalize the model with `publish` once all required outputs are present.  

## Constraints / Guardrails
- Must be executed in the specified order.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  
- Cannot be repeated after completion due to single-use processing rules.  
- The `wall-preparation-sequence` must be available in the inventory before execution.
