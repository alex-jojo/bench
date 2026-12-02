---
name: dependency-fp09-r01
description: |
  Skill: Door Position Resolution via Sheet Calibration and Wall Network Construction
---

### Skill: Door Position Resolution via Sheet Calibration and Wall Network Construction  
**Purpose**  
Resolve door positions by calibrating fragments, stitching sheets, and constructing wall networks, then delegating to a canonical workflow for openings.  

**When to Use**  
- Required when `door_positions` is the target deliverable.  
- Valid when `east_metric` and `source_sheets` are present but `west_metric` is missing.  

**Inputs / Expected Context**  
- `east_metric` (from `calibrate_east_sheet`)  
- `source_sheets` (input fragments)  
- Available work units for calibration, stitching, and wall network construction.  

**Workflow**  
1. **Calibrate West Fragment**: If `west_metric` is missing, execute `calibrate_west_sheet` to produce it.  
2. **Stitch Sheets**: Use `stitch_sheets` with `east_metric` and `west_metric` to generate `assembled_plan`.  
3. **Extract Wall Axes**: Run `extract_wall_axes` to identify wall geometry.  
4. **Split Intersections**: Use `split_intersections` to break axes at crossings.  
5. **Weld Endpoints**: Join coincident endpoints with `weld_endpoints` to form `wall_network`.  
6. **Delegate to Canonical Workflow**: [reuse skill: wall-openings-workflow | when: wall_network | provides: walls_with_openings]  

**Verification**  
- Confirm `assembled_plan` and `wall_network` are in `available_outputs` before delegating.  
- Validate `walls_with_openings` appears after the workflow completes.  

**Constraints / Guardrails**  
- Requires `east_metric` as a prerequisite.  
- Cannot omit calibration if `west_metric` is missing.  
- Work units must cover calibration, stitching, and wall network steps.  

**Output**  
- `walls_with_openings` via delegated workflow (no direct door position output)
