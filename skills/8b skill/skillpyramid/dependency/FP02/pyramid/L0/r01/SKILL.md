---
name: dependency-fp02-r01
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule**: To generate `door_positions`, the workflow requires prior completion of `calibrate_mosaic`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints` in sequence.  
**Applicability**: Validated in trajectory R01 (FP02), where these steps produced `wall_network` as a prerequisite for `resolve_door_positions`. The successful publication of `door_positions` confirms this dependency chain.  
**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` be applied earlier without `split_intersections` or `weld_endpoints`? The evidence does not rule this out, but the observed success depends on the networked wall structure.  
- **Tool Reordering**: Might `calibrate_mosaic` be optional if `assembled_plan` is already present? Trajectory R01’s starting stock includes `assembled_plan`, yet `calibrate_mosaic` was executed, suggesting it may be a required step even with preexisting data.  
**Citation**: Trajectory R01 (steps 1–5) demonstrates the irreversibility of this sequence; omitting any step would void the candidate (per tool rules).
