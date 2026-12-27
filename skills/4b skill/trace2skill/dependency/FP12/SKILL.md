# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



**Required Checks**
- Always verify available_outputs contains required deliverables before publishing
- Confirm prerequisite tools are called in correct sequence

**Critical Workflow**
1. After each operation, check available_outputs
2. If required output is missing, execute missing tool
3. Use references/correct_sequence.md for dependency order

**Verification Steps**
- Before publishing, explicitly check:
  - `walls_with_openings` exists after cut_openings
  - `assembled_plan` exists after stitching sheets
  - `metric_mosaic` exists after calibrating fragments

**Tool Selection Checklist**
1. Verify the required output's producible tool
2. Confirm the tool is not already in the inventory
3. Ensure the tool directly contributes to the target output
4. Avoid executing unrelated steps that void the candidate

**Reference Guidance**
See references/correct_sequence.md for:
- Required tool order
- Dependency relationships
- Critical output validation points

**Required Processing Sequence**
1. **Wall Model Construction**: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings
2. **Critical Path**: weld_endpoints → trace_rooms → build_floor_slabs
3. **Wall Opening Tasks**: Always process dependencies in sequence: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings

**Inventory Validation**
- Verify available_outputs before each step
- Confirm wall_solids, door_positions, and assembled_plan exist before cut_openings
- Use inspect to confirm: wall_axes, split_axes, wall_network, room_boundaries, and door_positions

**Initial State Checks**
- Ensure assembled_plan, floor_slabs, split_axes, and wall_network are present
- Avoid calibration steps unless assembling_plan is missing

**Safety Rules**
- Publish only when all required artifacts are confirmed in inventory
- Do not repeat completed processing steps



**Workflow Dependency Sequence**
Follow the logical order of operations from starting stock to deliverable. Use previous steps to infer required processing. Never repeat completed operations.

> [Reference: workflow-patterns.md](references/workflow-patterns.md) for detailed step-by-step processing sequences.


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed step-by-step processing sequences for required outputs
---

# Workflow Patterns

## Pattern: Target Output First
Always start with the tool that directly produces the required deliverable. For example:

1. For "walls_with_openings":
   - Call `cut_openings` before `resolve_door_positions`
2. For "metric_mosaic":
   - Stitch sheets first: `stitch_sheets` → `calibrate_east_sheet` → `calibrate_west_sheet` → `calibrate_mosaic`

## Pattern: Input Validation
Before calling any tool:
1. Check `available_outputs` for required inputs
2. Skip tools with missing prerequisites
3. Use `inspect` to confirm inventory state

## Pattern: Avoid Redundant Steps
Skip processing that doesn't contribute to the final output. For example:
- Don't call `weld_endpoints` if wall axes are already connected
- Don't resolve door positions before walls_with_openings is created

