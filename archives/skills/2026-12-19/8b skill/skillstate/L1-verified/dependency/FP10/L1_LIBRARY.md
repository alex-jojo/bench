# L1 Skill Library

## FP10-001

The action 'build_wall_footprints' was executed with the work_order_id 'floor-plan-FP10-training-R08', but resulted in a 'candidate_void' status. The pre-call inventory included ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'], which were removed post-action. The operation consumed 1 work unit and 1 remaining call, ending the work order with irreversible failure. Hypothesis: The presence of required inputs and the execution of 'build_wall_footprints' on the available outputs predicted the 'candidate_void' status due to missing prerequisites or repeated processing.

## FP10-002

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP10-training-R08', producing 'assembled_plan' and consuming 1 work unit. The pre-call inventory included 'source_sheets', and the post-call inventory added 'assembled_plan'. Remaining calls decreased by 1 (from 14 to 13), work units reduced by 1 (from 12 to 11). No failures or voids recorded. The operation status is confirmed as processing_completed, with no conflicting prerequisites or resource depletion detected.

## FP10-003

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP10-training-R01', adding 'door_positions' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 10 to 9 and work_units from 8 to 7. The operation completed successfully, with no failures recorded, and 'door_positions' now present in the inventory for subsequent processing steps.

## FP10-004

build_floor_slabs execution analysis for floor-plan FP10 training cases

Action: build_floor_slabs
Arguments: {"work_order_id": "floor-plan-FP10-training-R02"}
Immediate effect: operation_status: processing_completed, added: ["floor_slabs"], removed: [], resource changes: work_units -1, remaining_calls -1

Pre-call inventory (last confirmed): available_outputs included ["assembled_plan", "door_positions", "metric_mosaic", "room_boundaries", "source_sheets", "split_axes", "wall_axes", "wall_network"]

Hypothesis: The action succeeded due to presence of required inputs in pre-call inventory, producing floor_slabs as expected. The operation status indicates successful processing without failure or voiding. Resource costs align with defined work unit and call deductions. The added floor_slabs output is confirmed in post-call inventory snapshots across multiple cases.

Testable pre-call conditions: 1) Required_output "floor_slabs" must be absent from available_outputs 2) Work_units ≥1 3) Remaining_calls ≥1 4) No candidate_voided status. Exact status names: processing_completed (expected), processing_failed (contradicted), candidate_voided (contradicted). Uncertainty remains about direct dependencies when only one outcome is observed. No inverse assumptions or hidden identifiers used.

## FP10-005

Calibrate the assembled drawing to produce metric_mosaic.

**Action**: `calibrate_mosaic` with `work_order_id`: `floor-plan-FP10-training-R01`
**Immediate Effect**: Added `metric_mosaic` to available_outputs; consumed 1 call and 1 work unit. Pre-call inventory included `assembled_plan` and `source_sheets`. Processing succeeded without prerequisites missing or resource depletion. Hypothesis: The presence of `assembled_plan` and valid work units enabled successful calibration, producing `metric_mosaic` as expected.

## FP10-006

The action 'trace_rooms' requires 'assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes', and 'wall_network' in available_outputs to produce 'room_boundaries'. It consumes 1 call and 1 work unit, reducing remaining_calls and work_units. Success depends on these prerequisites being present, as evidenced by 11 consistent executions. Two uncertain cases show null predictions, possibly due to missing 'wall_network' or other unobserved factors. The tool's output is reliably added when prerequisites are met, but failures remain unexplained without further data.

## FP10-007

split_intersections was executed, adding 'split_axes' to available_outputs, consuming 1 call and 1 work unit. The action successfully processed across multiple work orders, with no failures recorded in the operation status. The immediate effect included the addition of 'split_axes' and reduction of remaining_calls and work_units by 1, as observed in all cases.

## FP10-008

The action 'extract_wall_axes' was executed with work_order_id 'floor-plan-FP10-training-R01', adding 'wall_axes' to available_outputs. This operation consumed 1 remaining call and 1 work unit, confirmed by pre-call inventory containing 'assembled_plan', 'metric_mosaic', and 'source_sheets'. The hypothesis is that 'extract_wall_axes' succeeds when starting_stock includes these artifacts and the work_order_id matches, as evidenced by consistent processing_completed status across multiple cases.

## FP10-009

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP10-training-R02', resulting in the addition of 'wall_footprints' to available_outputs. This consumed 1 remaining call and 1 work unit, reducing remaining_calls from 9 to 8 and work_units from 7 to 6. The operation status is processing_completed, with no removed outputs and an empty feedback field. The inventory now includes 'wall_footprints' alongside existing outputs like 'assembled_plan', 'door_positions', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'wall_solids'.

## FP10-010

The action 'weld_endpoints' produces 'wall_network' when executed, consuming 1 work unit and 1 call. It requires no explicit prerequisites in the examples, though 'wall_axes' appears in starting_stock across multiple contexts. The operation consistently adds 'wall_network' to available_outputs without resource depletion, with 10/12 instances showing matching 'processing_completed' status. Two cases show null predictions, indicating uncertainty about prerequisite validation or inventory tracking. The tool's execution depends on existing wall structures but does not require specific prior processing steps, leaving its exact dependencies unobserved.

## FP10-011

The action 'extrude_walls' produces 'wall_solids' and consumes one work unit and one call. It executes successfully when 'wall_solids' is absent from available_outputs, resources (work_units ≥1, remaining_calls ≥1) are sufficient, and the work_order_id is valid. The operation adds 'wall_solids' to available_outputs and sets status to 'processing_completed'. Predictions of 'processing_completed' align with expected outcomes in 10 cases, while 2 cases show uncertainty due to missing 'wall_solids' in inventory or resource constraints. No counterexamples exist, and prerequisites are not explicitly defined in tool specifications.

## FP10-012

{
  "action": "cut_openings",
  "arguments": {
    "work_order_id": "floor-plan-FP10-training-R04"
  },
  "immediate_effect": {
    "operation_status": "processing_completed",
    "added": ["walls_with_openings"],
    "removed": [],
    "state_diff": [
      {"path": "/available_outputs", "op": "added", "after": "walls_with_openings"},
      {"path": "/remaining_calls", "op": "changed", "before": 9, "after": 8},
      {"path": "/work_units", "op": "changed", "before": 7, "after": 6}
    ]
  },
  "prerequisites": [
    "door_positions",
    "wall_solids"
  ],
  "hypothesis": "The action 'cut_openings' succeeds when 'door_positions' and 'wall_solids' are present in the pre-call inventory, adding 'walls_with_openings' to available_outputs and consuming 1 work unit and 1 call."
}
