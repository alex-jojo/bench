---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Ensure all required outputs are generated in available_outputs before publishing. Follow assembly workflow steps: stitch_sheets → calibrate_mosaic to create complete_model. Verify starting_stock before processing to avoid redundant operations.

**Key Principles:**
1. Calibrate east/west sheets first to establish a unified coordinate system
2. Reuse starting stock outputs (e.g., east_metric, west_metric) to avoid redundant processing
3. Process wall operations in sequence: extract_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions → extrude_walls → cut_openings

**Validation Checkpoint:**
- Confirm assembled_plan exists before proceeding to wall processing
- Verify wall_network is fully connected before tracing rooms
- Use inspect to verify available_outputs before publish
- Always check starting_stock for available outputs before processing
- Use the exact tool that produces the required output when its inputs are available



## Critical Steps
1. Check available_outputs for required deliverable
2. Select tool that produces exact required output
3. Avoid redundant processing steps
4. Use inspect to validate intermediate results before publishing

## Tool Selection Guide
- cut_openings → walls_with_openings
- extrude_walls → wall_solids
- stitch_sheets → assembled_plan
- calibrate_mosaic → metric_mosaic


## Validation Check

Before publishing, run 'inspect' to confirm all required outputs (e.g., 'walls_with_openings') are present in available_outputs.

### Critical Step Enforcement
If the target output depends on a specific tool (e.g., 'cut_openings'), explicitly call that tool even if other operations seem redundant.