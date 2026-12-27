---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Enforce sequence: calibrate_mosaic → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → extrude_walls → cut_openings → publish. Validate metric_mosaic, wall_axes, split_axes, wall_network, door_positions, and floor_slabs before publishing. Check starting_stock for assembled_plan, metric_mosaic, and split_axes as initial inputs. Do not repeat processing steps; use inspect to verify outputs before proceeding. Verify initial state: Confirm available_outputs contains assembled_plan and metric_mosaic before starting. Step-by-step: Use inspect to verify available_outputs after each step. Confirm floor_slabs, wall_solids, door_positions, walls_with_openings in inventory. Only publish when all artifacts are confirmed in available_outputs.

See references/workflow-patterns.md for detailed step sequences


## Workflow Verification

## Workflow Verification

1. Before submission, always run `inspect` to confirm all required outputs are in available_outputs
2. For `walls_with_openings`:
   - If missing, execute `cut_openings` tool
   - Ensure this step is called before any step that depends on it
3. Follow the exact sequence of tools specified in the work order documentation