---
name: dependency-fp08-r01
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver door positions (`door_positions`), the sequence must include calibrating the assembled mosaic (`calibrate_mosaic`), extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), welding endpoints into a network (`weld_endpoints`), building wall footprints (`build_wall_footprints`), and tracing rooms (`trace_rooms`) before resolving door positions via `resolve_door_positions`.  

**Applicability**: This order is validated in trajectory `R01` (FP08), where these steps incrementally build prerequisites for door position calculation. The final `publish` step succeeds only after `door_positions` is generated, confirming its necessity.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `resolve_door_positions` be executed earlier if wall network data (`wall_network`) is precomputed? The evidence does not test this, so it remains untested.  
- **Tool Redundancy**: Steps like `stitch_sheets` (producing `assembled_plan`) are included in starting_stock, but their role in this task is indirect. Their inclusion may depend on instance-specific requirements.  

**Observations**:  
- **Confirmed**: `door_positions` requires wall network and room boundaries as inputs (steps 4–6).  
- **Rules Out**: Skipping `weld_endpoints` or `trace_rooms` would void the dependency chain, as seen in the irreversible failure of repeated operations.  
- **Single-Example Limitation**: This trajectory does not establish universal rules; other instances may vary.  

**Citation**: Trajectory `R01` (FP08) demonstrates this sequence as successful, with `process_score` reaching 1.0 upon publication.
