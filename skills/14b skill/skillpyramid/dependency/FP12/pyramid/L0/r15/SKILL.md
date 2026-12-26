---
name: dependency-fp12-r15
description: |
  Provisional Skill: Floor Slab Delivery Workflow
---

### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), **weld endpoints** (`weld_endpoints`) must first generate a wall network (`wall_network`), then **trace rooms** (`trace_rooms`) must identify room boundaries (`room_boundaries`), and finally **build floor slabs** (`build_floor_slabs`) can be executed. Submission via `publish` is valid only when `floor_slabs` is confirmed in inventory.

**Applicability:**  
- **Trajectory R15** confirms this sequence:  
  - `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`  
  - Starting stock included `wall_axes` and `split_axes`, but `wall_network` was explicitly required for `trace_rooms`.  
  - `floor_slabs` was the sole required output for acceptance.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` bypass `weld_endpoints` if `wall_network` already existed in starting_stock?  
- **Ruled Out:** `calibrate_east_sheet`/`calibrate_west_sheet` were unused here, but their outputs (`east_metric`, `west_metric`) are unrelated to `floor_slabs`.  

**Alternative Explanations Preserved:**  
- The dependency chain assumes `wall_network` is mandatory for `trace_rooms`. If `wall_network` could be derived from `wall_axes` directly (without `weld_endpoints`), this would be an alternative path. However, R15’s success depends on the explicit use of `weld_endpoints`.
