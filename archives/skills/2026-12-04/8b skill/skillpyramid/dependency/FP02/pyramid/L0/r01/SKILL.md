---
name: dependency-fp02-r01
description: |
  Provisional Skill: Door Position Resolution via Wall Network Integration
---

### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Supported Rules**:  
1. **Calibration First**: `calibrate_mosaic` must precede axis extraction to align fragments (`assembled_plan` → `metric_mosaic`).  
2. **Axis Splitting**: `split_intersections` on `wall_axes` is required to resolve conflicting geometries before welding.  
3. **Network Formation**: `weld_endpoints` on split axes produces a coherent `wall_network`, which is a prerequisite for `resolve_door_positions`.  
4. **Direct Output**: `resolve_door_positions` directly generates the target `door_positions` when applied to a validated wall network.  

**Applicability**:  
This sequence is valid for work orders requiring door positions from fragmented plans with intersecting walls. It assumes starting stock includes `assembled_plan` and `source_sheets`.  

**Unresolved Cases**:  
- **Alternative Paths**: Could `resolve_door_positions` bypass `split_intersections`/`weld_endpoints` if walls are pre-aligned? (Evidence does not confirm or deny.)  
- **Calibration Dependency**: Does `calibrate_mosaic` always require `assembled_plan`, or could other fragments (e.g., `east_metric`, `west_metric`) suffice? (Trajectory R01’s success does not generalize.)  

**Citations**:  
- Trajectory R01: `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `publish` achieved task success.  
- Observations confirm each step’s output is necessary for subsequent tools (e.g., `split_axes` enables `wall_network`).  

**Note**: This skill is provisional; other workflows may exist but are untested in this instance.
