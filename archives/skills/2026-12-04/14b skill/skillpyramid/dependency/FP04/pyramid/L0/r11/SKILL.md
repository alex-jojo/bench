---
name: dependency-fp04-r11
description: |
  Provisional Skill: Room Floor Slab Generation
---

### Provisional Skill: Room Floor Slab Generation

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, first generate a wall network via `weld_endpoints` (requires `wall_axes` or `split_axes`), then identify room boundaries with `trace_rooms`, and finally execute `build_floor_slabs`. This sequence ensures room boundaries are derived from a connected wall structure.

**Applicability:**  
- **Confirmed Precondition:** `wall_axes`/`split_axes` must exist in starting_stock (as in R11).  
- **Required Steps:**  
  1. `weld_endpoints` (joins wall endpoints into a network).  
  2. `trace_rooms` (identifies room boundaries from the network).  
  3. `build_floor_slabs` (uses room boundaries to generate slabs).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `extrude_walls` → `cut_openings` → `trace_rooms` achieve the same outcome? (Not ruled out by R11.)  
- **Alternative Paths:** Does `stitch_sheets` → `calibrate_mosaic` affect `trace_rooms` input requirements? (No evidence in R11.)  

**Observations from R11:**  
- Starting stock included `wall_axes`, enabling `weld_endpoints`.  
- `trace_rooms` depended on `wall_network` (produced by `weld_endpoints`).  
- `build_floor_slabs` required `room_boundaries` (produced by `trace_rooms`).  

**Limitations:**  
This trajectory does not confirm whether `split_axes` alone (without `weld_endpoints`) could suffice for `trace_rooms`. Other instances may require different preprocessing.
