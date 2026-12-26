# Floor Slab Construction and Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for enclosed rooms and submit the deliverable when starting inventory lacks `floor_slabs`.

## Possible Strategies
1. Verify `floor_slabs` absence via `inspect`  
2. Execute `build_floor_slabs` to generate required output  
3. Confirm successful creation with `inspect`  
4. Submit deliverable using `publish` when all prerequisites are met  

## Retrieved Lessons
- **Mandatory Construction**: `build_floor_slabs` is required before `publish` (validated by publication rejections in dependency-fp01-r03/r06).  
- **Single-Use Operation**: `build_floor_slabs` consumes 1 work unit and cannot be repeated.  
- **Inventory Dependency**: Submission requires `floor_slabs` to be in `available_outputs`.  

## Execution Checklist
1. **Initial Inspection**:  
   - Use `inspect` to confirm `floor_slabs` is absent from `available_outputs`  
2. **Construct Floor Slabs**:  
   - Execute `build_floor_slabs` (cost: 1 work unit)  
3. **Post-Construction Verification**:  
   - Use `inspect` to confirm `floor_slabs` is now in inventory  
4. **Submission**:  
   - Call `publish` only when `floor_slabs` is confirmed in `available_outputs`  

## Cautions
- **Resource Limits**: 12 work units are available; reserve for critical steps  
- **No Parallel Paths**: `build_floor_slabs` must run sequentially  
- **Submission Failure**: Publishing without `floor_slabs` will reject the deliverable  
- **Single-Use Risk**: Repeating `build_floor_slabs` after success will void the candidate  

Current observations and environment feedback always override this skill.