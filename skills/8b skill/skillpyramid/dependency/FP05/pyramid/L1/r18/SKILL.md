---
name: dependency-fp05-r18
description: |
  Provisional Skill: Floor Slab Construction Sequence with Wall Network Reuse
---

### Provisional Skill: Floor Slab Construction Sequence  
**Supported Rules**:  
1. **Dependency Chain**: To produce `floor_slabs`, the following steps must be executed in sequence:  
   - [reuse skill: construct-wall-network | when: wall_network missing | provides: wall_network]  
   - `build_wall_footprints` → `wall_footprints` (foundation for walls).  
   - `trace_rooms` → `room_boundaries` (defines room enclosures).  
   - `build_floor_slabs` (final output).  
2. **Publication Requirement**: `floor_slabs` must be present in the inventory to trigger `publish`.  

**Applicability**:  
This sequence is valid for work orders requiring `floor_slabs` as the deliverable, given starting stock including `assembled_plan`, `split_axes`, and calibrated sheets (`east_metric`, `west_metric`).  

**Unresolved Cases**:  
- **Alternative Path**: Could `calibrate_mosaic` (assembled drawing calibration) precede `weld_endpoints`? The trajectory does not test this, but the evidence confirms `assembled_plan` was already available in starting stock.  
- **Skippable Steps**: Is `split_intersections` or `extract_wall_axes` required? The trajectory skips these, but their absence is not ruled out in other contexts.  

**Observations**:  
- Trajectory `R18` confirms success via sequential processing, with each step contributing to the process score (0.2 → 1.0).  
- `publish` was accepted only after `floor_slabs` was generated, validating the final dependency.  

**Caveat**: This skill is provisional and applies to the specific instance. Other work orders may require additional steps or differ in order.
