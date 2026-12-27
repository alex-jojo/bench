# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish. Always check for door_positions before applying cut_openings. Confirm all artifacts (assembled_plan, floor_slabs, walls_with_openings, room_boundaries, door_positions) are in confirmed inventory before publishing.

Use `inspect` to verify inventory state before each processing step. Validate that door_positions exists before using cut_openings. Monitor work units and calls to avoid exceeding limits. Check available_outputs after each step to confirm outputs are present before proceeding.

Always verify required outputs in available_outputs before executing steps. For example, 'walls_with_openings' requires 'wall_solids' from 'extrude_walls'.

Prioritize critical steps that directly contribute to the target output. Execute 'cut_openings' immediately after 'extrude_walls' to generate 'walls_with_openings'.

Use the 'inspect' tool to validate intermediate outputs before proceeding to avoid missing required inputs.

Always call stitch_sheets to assemble drawing fragments. Verify required_output presence in available_outputs before publish. Use inspect to confirm output completeness after critical processing steps.

For all deliverables: 1) Call stitch_sheets if starting_stock contains fragments 2) Check required_output in available_outputs before publish 3) Inspect after wall_solids, door_positions, and assembled_plan.

Always call the resolve_door_positions tool when door_positions is required. Verify available_outputs after each critical operation using the inspect tool. Consult tool produces fields to confirm output dependencies.

Always call the specific tool that produces the required_output. Verify that the required_output is present in available_outputs before publishing. Do not assume intermediate outputs satisfy final requirements.

Always verify required outputs (e.g. 'walls_with_openings') are available in the inventory before attempting dependent operations. Follow the sequence: cut_openings → resolve_door_positions to ensure dependencies are met.


## Workflow Patterns

## Workflow Patterns

### Dependency Check
- Check available_outputs for required inputs before executing steps
- Example: 'walls_with_openings' requires 'wall_solids' from 'extrude_walls'

### Critical Step Prioritization
- Execute steps that directly produce target outputs first
- Example: 'cut_openings' must follow 'extrude_walls'

### Validation Check
- Use 'inspect' to confirm input availability
- Example: Verify 'wall_solids' exists before 'cut_openings'

### Output Verification
- Always verify required_output presence in available_outputs before publish
- Example: Confirm 'assembled_plan' exists before submission

### Processing Order
- Follow sequence: cut_openings → resolve_door_positions to ensure dependencies are met

## References

## References

[workflow-patterns.md](references/workflow-patterns.md): Detailed examples of dependency checks, step prioritization, and validation patterns
[required-output-checks.md](references/required-output-checks.md): Validation patterns and dependency chains for critical outputs

## File references/required-output-checks.md

## Required Output Checks

### Key Validation Rules
- Always call stitch_sheets if starting_stock contains fragments
- Verify required_output presence in available_outputs before publish
- Inspect after wall_solids, door_positions, and assembled_plan
- Check for door_positions before cut_openings
- Confirm assembled_plan exists before submission

### Critical Dependencies
- 'walls_with_openings' requires 'wall_solids' from 'extrude_walls'
- 'assembled_plan' requires 'stitch_sheets'
- 'metric_mosaic' requires 'calibrate_mosaic'
- 'door_positions' requires 'resolve_door_positions'

### Processing Sequence
1. build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish
2. stitch_sheets → assembled_plan → calibrate_mosaic → metric_mosaic

## File references/workflow-patterns.md

## Workflow Patterns

### Dependency Check
- Always verify required outputs in available_outputs before executing steps
- Example: 'walls_with_openings' requires 'wall_solids' from 'extrude_walls'

### Critical Step Prioritization
- Execute steps that directly produce target outputs first
- Example: 'cut_openings' must follow 'extrude_walls'

### Validation Check
- Use 'inspect' to confirm input availability
- Example: Verify 'wall_solids' exists before 'cut_openings'

### Output Verification
- Always verify required_output presence in available_outputs before publish
- Example: Confirm 'assembled_plan' exists before submission

### Processing Order
- Follow sequence: cut_openings → resolve_door_positions to ensure dependencies are met

