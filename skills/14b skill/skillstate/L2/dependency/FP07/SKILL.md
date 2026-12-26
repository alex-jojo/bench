# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains assembled_plan, east_metric, room_boundaries, source_sheets, split_axes, wall_axes, wall_footprints, wall_network, west_metric, Adds floor_slabs to available_outputs; consumes 1 work unit and 1 remaining call. Submission success depends on required_output: if floor_slabs is the target (e.g., R01, R13, R18), publication is accepted; if the target requires additional outputs like walls_with_openings (e.g., R04, R09), submission fails unless those are also present. (evidence: FP07-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, and west_metric, Adds wall_footprints to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1. Operation status is processing_completed. (evidence: FP07-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains source_sheets, add east_metric to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP07-005)

The effect is unknown when no single branch applies.

### Unresolved

- Deliverable acceptance for required_output (e.g., floor_slabs, complete_model) requires additional processing steps (e.g., trace_rooms, cut_openings) not explicitly documented in the training evidence. The presence of east_metric alone does not guarantee submission success.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains east_metric and source_sheets, Adds west_metric to inventory, decrements remaining_calls and work_units by 1 (evidence: FP07-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' && 'walls_with_openings' in available_outputs, publication_accepted (evidence: FP07-013)
- When required_output == 'complete_model' && 'walls_with_openings' in available_outputs && 'floor_slabs' in available_outputs, publication_accepted (evidence: FP07-013)
- When required_output == 'complete_model' && ('walls_with_openings' not in available_outputs || 'floor_slabs' not in available_outputs), publication_rejected (evidence: FP07-013)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty exists in cases where 'cut_openings' was executed but the resulting 'walls_with_openings' status was not observed (e.g., FP07-013's 'uncertain case'). Additionally, the interaction between 'floor_slabs' presence and 'complete_model' acceptance may depend on unobserved prerequisites like 'build_floor_slabs' execution.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, west_metric, Adds wall_axes to inventory, decreases work_units by 1, decreases remaining_calls by 1 (evidence: FP07-009)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance depends on downstream outputs like floor_slabs or door_positions being completed, which were missing in cases with rejected submissions (R07, R08, R15, R17, R19). This dependency is not captured by the immediate effect of extract_wall_axes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains wall_axes and wall_network, add wall_solids to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP07-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, west_metric, door_positions is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: FP07-004)
- When available_outputs lacks assembled_plan or east_metric or source_sheets or split_axes or wall_axes or west_metric, candidate_void is triggered, work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: FP07-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains wall_axes and assembled_plan, east_metric, source_sheets, west_metric, split_axes is added to available_outputs, remaining_calls and work_units decrease by 1 (evidence: FP07-008)
- When required_output is present in available_outputs after split_axes is added, publication is accepted (evidence: FP07-008)
- When required_output is not present in available_outputs after split_axes is added, publication is rejected (evidence: FP07-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains east_metric, source_sheets, and west_metric, assembled_plan is added to available_outputs, work_units decreases by 1, and remaining_calls decreases by 1 (evidence: FP07-003)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on required_output completion, which may require additional steps beyond stitch_sheets (e.g., R01 succeeded with floor_slabs but R07/R08/R15/R17/R19 failed due to missing outputs like walls_with_openings or door_positions). The required_output's dependencies are not explicitly resolved by stitch_sheets alone.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains assembled_plan, wall_axes, and wall_network, Adds room_boundaries to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: FP07-007)
- When available_outputs lacks assembled_plan, wall_axes, or wall_network, or prior irreversible failure exists, Marks candidate_voided as true, decrements remaining_calls by 1, decrements work_units by 1, ends work_order (evidence: FP07-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, west_metric, Adds wall_network to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1 (evidence: FP07-011)

The effect is unknown when no single branch applies.
