---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always verify required outputs in available_outputs before publishing
2. Track required output production path to its producing tool
3. Follow tool documentation to identify necessary processing steps
4. Use inspect to confirm output status before submission
5. Do not assume prior operations will produce required outputs; explicitly call necessary tools
6. Always use starting stock outputs to avoid redundant processing
7. Ensure critical tools like `build_floor_slabs` are executed in the correct order
8. Always verify that required outputs are explicitly produced by their designated tools (check 'produces' field)
9. Use 'inspect' to confirm required outputs are in available_outputs
10. Only call tools that explicitly produce needed outputs
11. Never publish until all required artifacts are confirmed
12. Before publishing, verify that all required outputs (e.g., floor_slabs) are generated and available in the inventory
13. Always align actions with exact deliverables defined in the task

### Key Workflow Steps
1. Start with foundational operations (e.g., build_wall_footprints, extrude_walls) to establish required inputs
2. Reuse pre-existing outputs from starting stock (e.g., wall_footprints, wall_solids)
3. Validate prerequisites (e.g., resolve_door_positions) before modifying geometry

### Operation Order
Process dependencies in logical sequence: foundation → axes → solids → modifications. Avoid reverse operations that create missing inputs.

### Critical Processing Sequence
Follow this sequence: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → extrude_walls → build_floor_slabs → calibrate_mosaic → stitch_sheets. Always reuse starting_stock outputs first. Verify all required artifacts (floor_slabs, walls_with_openings, assembled_plan) are confirmed in inventory before publishing.

### Validation Check
Always confirm available_outputs contain required artifacts before initiating new processing steps. DO NOT repeat processing operations. Check episode_completed_operations for completed steps before attempting new ones. Use inspect to confirm available_outputs matches required artifacts before publication.


### Key Checks
1. Use 'inspect' to confirm required outputs are in available_outputs
2. Only call tools that explicitly produce needed outputs
3. Never publish until all required artifacts are confirmed

[See references/dependency-checks.md for detailed dependency validation patterns]
