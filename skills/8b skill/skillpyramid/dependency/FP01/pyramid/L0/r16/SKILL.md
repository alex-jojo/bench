---
name: dependency-fp01-r16
description: |
  Skill: Resolving Door Positions Requires Splitting Wall Axes and Welding Endpoints
---

### Skill: Resolving Door Positions Requires Splitting Wall Axes and Welding Endpoints  
**Supported Rules**:  
1. **Sequence Dependency**: To resolve door positions (`door_positions`), the wall axes must first be split at intersections (`split_intersections`) to create `split_axes`, and coincident endpoints must be welded into a wall network (`weld_endpoints`). This sequence ensures accurate alignment of openings with the wall structure.  
   - **Applicability**: Valid when `wall_axes` and `source_sheets` are in the inventory, and the target output is `door_positions`.  
   - **Evidence**: Trajectory `R16` successfully generated `door_positions` after `split_intersections` (step 1) and `weld_endpoints` (step 2).  

2. **Inventory Prerequisite**: The `assembled_plan` and calibrated fragments (`east_metric`, `west_metric`) must be present to validate the wall network before resolving door positions.  
   - **Applicability**: Required for cross-referencing fragment alignment.  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be resolved without splitting intersections (e.g., using raw `wall_axes`)? The evidence in `R16` rules this out, as `split_axes` was explicitly used. However, other trajectories might test this possibility.  
- **Missing Inputs**: If `split_axes` or `wall_network` is absent, resolving door positions fails. This is a general rule inferred from the single example.  

**Citations**:  
- Trajectory `R16` (steps 1–3) demonstrates the necessity of `split_intersections` → `weld_endpoints` → `resolve_door_positions`.  
- The terminal `publication_accepted` confirms `door_positions` as the deliverable.  

**Note**: This skill applies to instances with fragmented plans requiring alignment (`assembled_plan`) and calibrated metrics (`east_metric`, `west_metric`).
