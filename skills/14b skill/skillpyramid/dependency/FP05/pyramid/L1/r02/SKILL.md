---
name: dependency-fp05-r02
description: |
  Provisional Skill: Floor Slab Construction Workflow
---

### Provisional Skill: Floor Slab Construction Workflow

**Supported Rule**:  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Stitch fragments** (`stitch_sheets`) to assemble the plan.  
2. **Extract wall axes** (`extract_wall_axes`) → [reuse skill: wall-network-construction | when: wall axes extracted | provides: connected wall network]  
3. **Build wall footprints** (`build_wall_footprints`) and **trace room boundaries** (`trace_rooms`) to define spatial enclosures.  
4. Finally, **construct floor slabs** (`build_floor_slabs`) using the traced room boundaries.  

**Applicability**:  
This workflow was confirmed in trajectory **R02** (observed in steps 1–7). The `floor_slabs` output was achieved only after completing all preceding operations, which established room boundaries as a prerequisite.  

**Unresolved Cases**:  
- **Untested possibilities**: Alternative paths (e.g., reordering `split_intersections` and `weld_endpoints`) or shortcuts (e.g., skipping `trace_rooms` if room boundaries are pre-defined) are not ruled out by this evidence.  
- **Evidence rules out**: Direct construction of `floor_slabs` without first tracing room boundaries (`trace_rooms`), as this step was mandatory in the successful trajectory.  

**Note**: A single trajectory cannot confirm universal dependencies. Future tasks should verify if `trace_rooms` is strictly necessary or if other methods (e.g., using `wall_network` directly) could substitute it.
