# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify required outputs like floor_slabs, door_positions, and walls_with_openings exist in inventory before submission. Follow construction sequences: trace_rooms → extrude_walls → build_floor_slabs and extrude_walls → cut_openings → walls_with_openings. Implement validation checkpoints after each major processing step. Use inspect tool periodically to validate inventory state, especially before critical steps like publication. Confirm all artifacts are in inventory before submission. Failure penalty: Premature publication with missing artifacts will void the work order.

## Key Workflow Principles
- Process structural foundations first: resolve wall axes, networks, and solids before door positions or openings. Follow dependency order: build_floor_slabs → extrude_walls → cut_openings → resolve_door_positions → publish.
- Prioritize direct prerequisites: execute steps that directly produce required outputs (e.g., walls_with_openings for door positions). Minimize intermediate operations.
- Leverage preassemblies: reuse assembled_plan, wall_axes, and other starting stock outputs to avoid redundant processing.

### Validation Checklist
Always inspect available_outputs before actions. Verify starting_stock availability and prerequisite outputs (e.g., floor_slabs, wall_network) exist. Confirm all deliverable dependencies (e.g., walls_with_openings) are complete before using publish.


## New Section

## Dependency Handling
1. Always check available_outputs contains exactly the required_output
2. Execute missing processing steps in correct order
3. Use inspect to validate intermediate outputs
4. Never submit without confirming all prerequisites
5. Track tool-output dependencies explicitly
6. Follow output chain to ensure all artifacts for deliverables are generated

See [references/workflow-dependencies.md](references/workflow-dependencies.md) for detailed dependency patterns

## File references/workflow-dependencies.md

## Dependency Handling Patterns
### Required Output Verification
Before publishing, ensure inventory contains:
- All outputs specified in task target
- Outputs produced by required processing steps

### Prerequisite Tracking
Use inspect tool to:
1. Identify missing outputs
2. Execute needed processing in correct order
3. Avoid redundant operations

### Common Pitfalls
- Premature submission
- Irrelevant output generation
- Missing critical processing steps

