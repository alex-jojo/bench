# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using available source sheets and submit the deliverable.

## Possible Strategies
1. **Direct Construction**: Use `build_floor_slabs` directly on `source_sheets` to produce `floor_slabs`, as the starting stock explicitly includes `source_sheets`. 
2. **Validation Check**: Confirm `floor_slabs` is generated before publication to avoid rejection. 

## Retrieved Lessons
- **Mandatory Step**: `build_floor_slabs` must precede `publish` (from `dependency-fp12-r04` and `dependency-fp12-r16`). 
- **Sequence Dependency**: While `trace_rooms` is typically required in other workflows (e.g., `dependency-fp12-r08`), this task bypasses it due to the direct availability of `source_sheets` in the starting stock. 
- **Single-Use Compliance**: Ensure `build_floor_slabs` is executed only once, as repeated calls void the candidate (from `dependency-fp12-r16`). 

## Execution Checklist
1. **Inspect Inventory**: Confirm `source_sheets` is available via `inspect`. 
2. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs`. 
3. **Verify Completion**: Use `inspect` to ensure `floor_slabs` is in the confirmed inventory. 
4. **Publish Deliverable**: Call `publish` only when `floor_slabs` is confirmed. 

## Cautions
- **No Room Tracing**: Omit `trace_rooms` since `source_sheets` are already provided, avoiding unnecessary steps. 
- **Single Execution**: Do not repeat `build_floor_slabs` to prevent invalidation. 
- **Publication Dependency**: Missing `floor_slabs` will reject the deliverable (validated in `dependency-fp12-r04`). 

Current observations and environment feedback always override this skill.