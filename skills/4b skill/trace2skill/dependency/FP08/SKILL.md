---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify required outputs (e.g., stitch_sheets, calibrate_mosaic, extrude_walls, cut_openings, weld_endpoints, resolve_door_positions) exist in available_outputs before relying on starting stock or publishing. Never assume prior steps generate required artifacts.

### Critical Workflow Sequences
1. stitch_sheets → calibrate_mosaic → publish
2. split_intersections → weld_endpoints → resolve_door_positions → publish
3. extrude_walls → cut_openings → walls_with_openings

### Validation Checks
- Use `inspect` to confirm all required outputs are present in available_outputs
- Check `available_outputs` against deliverable requirements
- Ensure final tool matches requested deliverable (e.g., `publish` for assembled_plan)
- Avoid using irrelevant tools in final stages (e.g., don't use `build_floor_slabs` near completion)
- Verify `floor_slabs` and `wall_solids` exist before proceeding

### Key Principles
- Always verify starting_stock and available_outputs before processing
- Process dependencies in order that ensures prerequisites are available
- Avoid repeating completed processing operations
- Focus only on necessary steps for the final deliverable
- Use available outputs to minimize work units and calls

### Inventory Validation
Before publishing, inspect available_outputs to confirm:
- All required artifacts (e.g., door_positions) are present
- No missing dependencies from the requested deliverable

### Artifact Verification
Use `inspect` to confirm inventory state before each processing step. Avoid recalibrating when required outputs are already present in starting_stock.


## Assembly Patterns

Use stitch_sheets to register fragments. Validate assembled_plan compatibility with complete_model requirements. Confirm door_positions are integrated into the final model before publication.