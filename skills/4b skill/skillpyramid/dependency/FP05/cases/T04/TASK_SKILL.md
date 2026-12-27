# Wall Opening Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Modify architectural walls to include scheduled openings through sequential extrusion and cutting operations.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids if missing.
2. **Cut Openings**: Apply scheduled openings to wall solids to produce `walls_with_openings`.
3. **Publish**: Confirm all required artifacts before final submission.

## Retrieved Lessons
- **Sequential Workflow**: `extrude_walls` must precede `cut_openings` to ensure wall geometry is valid (model-construction-pipeline).
- **Scheduled Openings**: `cut_openings` directly produces `walls_with_openings`, requiring prior wall solids (dependency-fp05-r06).
- **Resource Constraints**: Limited work units (12) and calls (14) necessitate prioritizing critical steps.

## Execution Checklist
1. **Check Inventory**: Verify `wall_solids` are available. If missing:
   - **Execute**: `extrude_walls` to generate `wall_solids`.
2. **Apply Openings**: 
   - **Execute**: `cut_openings` to produce `walls_with_openings`.
3. **Confirm Outputs**: Ensure `walls_with_openings` is in confirmed inventory.
4. **Publish**: Use `publish` tool to finalize delivery when all artifacts are validated.

## Cautions
- **Single-Use Processing**: Repeating completed steps (e.g., `extrude_walls`) voids the candidate.
- **Resource Management**: Track work units (12) and calls (14) to avoid exceeding limits.
- **Dependency Chain**: Missing `wall_solids` prevents `cut_openings`; ensure prior steps are completed.
- **Environment Feedback**: Current observations override this skill; adjust steps if unexpected outputs are missing.

Current observations and environment feedback always override this skill.