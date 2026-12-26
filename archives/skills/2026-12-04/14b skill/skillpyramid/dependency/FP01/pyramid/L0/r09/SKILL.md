---
name: dependency-fp01-r09
description: |
  Provisional Skill: Floor-Plan Assembly Workflow
---

### Provisional Skill: Floor-Plan Assembly Workflow

**Supported Rules**  
- **Walls → Openings → Rooms → Floors**: To deliver `complete_model`, first build wall footprints (`build_wall_footprints`), extrude walls (`extrude_walls`), resolve door positions (`resolve_door_positions`), and cut openings (`cut_openings`) to produce `walls_with_openings`. Then trace rooms (`trace_rooms`) to define boundaries, followed by building floor slabs (`build_floor_slabs`). This sequence ensures structural integrity and spatial coherence.  
- **Inventory Dependency**: All operations reuse existing `starting_stock` artifacts (e.g., `assembled_plan`, `wall_network`) and only execute missing steps. For example, `split_axes` and `wall_axes` were already present, so no recalibration was needed.  

**Applicability**  
- This workflow applies when the target is `complete_model` and the starting stock includes `assembled_plan`, `wall_network`, and calibrated fragments (`east_metric`, `west_metric`).  
- Trajectory **R09** confirms success with this sequence, using 7 calls and 6 work units.  

**Unresolved Cases**  
- **Untested Possibility**: Could `trace_rooms` be deferred until after `cut_openings`? The evidence does not rule this out, as room boundaries might still be inferable post-cutting.  
- **Alternative Paths**: If `stitch_sheets` or `calibrate_mosaic` were required, they would need to be tested separately. The current trajectory assumes `assembled_plan` is already validated.  

**Observations from R09**  
- All steps completed without voiding the candidate.  
- Final inventory included `walls_with_openings` and `floor_slabs`, satisfying the `complete_model` target.  
- No conflicts arose from reusing `starting_stock` artifacts.
