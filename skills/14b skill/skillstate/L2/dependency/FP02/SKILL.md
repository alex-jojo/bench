# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains assembled_plan, room_boundaries, and metric_mosaic, Adds floor_slabs to available_outputs, decrements remaining_calls by 1, and work_units by 1. (evidence: FP02-003)
- When required_output is complete_model and available_outputs contains walls_with_openings, Submission via publish succeeds when floor_slabs and walls_with_openings are both present. (evidence: FP02-003)
- When required_output is complete_model but available_outputs lacks walls_with_openings, Submission via publish fails despite floor_slabs being present. (evidence: FP02-003)

The effect is unknown when no single branch applies.

### Unresolved

- Whether missing walls_with_openings in required_output=complete_model cases is a direct prerequisite or an incidental stock issue

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes, and wall_network, Adds wall_footprints to available_outputs, decrements remaining_calls and work_units by 1 (evidence: FP02-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets', Adds 'metric_mosaic' to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1. (evidence: FP02-004)

The effect is unknown when no single branch applies.

### Unresolved

- The success of deliverable acceptance (e.g., publication of 'door_positions' or 'walls_with_openings') depends on additional steps beyond 'calibrate_mosaic', such as 'resolve_door_positions' for R01 or 'cut_openings' for R10. These dependencies are not captured by the direct prerequisites of 'calibrate_mosaic' and require separate rules.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' && available_outputs contains 'wall_solids', publication is accepted, adds 'walls_with_openings' to inventory, consumes 1 work unit and 1 call. No other inventory items are removed. (evidence: FP02-011)
- When required_output == 'complete_model' && available_outputs contains 'wall_solids' && available_outputs contains 'floor_slabs' && available_outputs contains 'room_boundaries', publication is accepted, adds 'walls_with_openings' to inventory, consumes 1 work unit and 1 call. No other inventory items are removed. (evidence: FP02-011)
- When required_output == 'floor_slabs' || (required_output == 'complete_model' && (available_outputs does not contain 'floor_slabs' || available_outputs does not contain 'room_boundaries')), publication is rejected. 'walls_with_openings' is added to inventory, but required_output is not met. Consumes 1 work unit and 1 call. (evidence: FP02-011)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes when required_output is 'complete_model' but 'floor_slabs' or 'room_boundaries' are missing (e.g., O3, O8, O16). Uncertainty remains about whether 'door_positions' or other items are implicit prerequisites for 'complete_model' publication. Some cases (e.g., O17, O20) show acceptance with 'floor_slabs' and 'room_boundaries' but not explicit confirmation of 'door_positions' presence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets and required_output is not walls_with_openings, Adds wall_axes to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: FP02-007)
- When available_outputs contains assembled_plan, metric_mosaic, source_sheets and required_output is walls_with_openings, Adds wall_axes to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: FP02-007)

The effect is unknown when no single branch applies.

### Unresolved

- The success of extract_wall_axes does not guarantee publication acceptance for deliverables requiring walls_with_openings, as subsequent operations like cut_openings and extrude_walls may be required but are not captured in this rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes, wall_footprints, wall_network, wall_solids is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: FP02-010)
- When required_output is walls_with_openings or complete_model, extrude_walls is required before cut_openings or build_floor_slabs can be executed (evidence: FP02-010)

The effect is unknown when no single branch applies.

### Unresolved

- Submission success for complete_model depends on door_positions and floor_slabs being present in available_outputs, but these are not guaranteed by extrude_walls alone. Cases like R02 and R08 show that even with wall_solids, missing door_positions or floor_slabs can lead to publication rejection.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_network', door_positions is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP02-002)
- When required_output != 'door_positions' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_network', door_positions is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP02-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes' and required_output is not 'split_axes', Adds 'split_axes' to available_outputs, consumes 1 remaining_call and 1 work_unit. Submission requires required_output to be in available_outputs for publication acceptance. (evidence: FP02-006)
- When available_outputs contains 'wall_axes' and required_output is 'split_axes', Adds 'split_axes' to available_outputs, consumes 1 remaining_call and 1 work_unit. Submission requires required_output to be in available_outputs for publication acceptance. (evidence: FP02-006)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on required_output being present in available_outputs, not directly on 'split_axes' production. Cases with required_output missing (e.g., R02, R03, R07, R08, R10, R16) resulted in publication_rejected despite 'split_axes' being present.
- The exact prerequisites for 'split_intersections' are not fully resolved. While 'wall_axes' is consistently present in pre-action states, it is unclear if other implicit prerequisites (e.g., 'assembled_plan', 'metric_mosaic', 'source_sheets') are strictly required or incidental.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains source_sheets and required_output is walls_with_openings, adds assembled_plan to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: FP02-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output is present in available_outputs, publication via publish succeeds when required_output (e.g., floor_slabs, walls_with_openings, complete_model) is confirmed alongside room_boundaries. Consumes 1 work unit and 1 remaining call. (evidence: FP02-005)
- When required_output is missing from available_outputs, publication via publish fails even if room_boundaries is present. Consumes 1 work unit and 1 remaining call. (evidence: FP02-005)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether intermediate steps like cut_openings or extrude_walls are implicitly required for complete_model submissions, as their presence is not explicitly tied to success in the examples.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'wall_axes', Adds 'wall_network' to available_outputs, consumes 1 work unit, and reduces remaining_calls by 1. (evidence: FP02-009)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on additional prerequisites beyond 'wall_network', such as 'floor_slabs' for room floor deliverables or 'walls_with_openings' for wall model deliverables. The presence of 'wall_network' alone does not guarantee successful submission.
