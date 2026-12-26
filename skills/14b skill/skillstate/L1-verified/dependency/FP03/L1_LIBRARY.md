# L1 Skill Library

## FP03-001

The action 'resolve_door_positions' caused 'candidate_void' despite pre-call inventory lacking 'door_positions', contradicting the single-use rule. This suggests the system incorrectly flagged reuse when the action was first-time, indicating a tracking error. Submission failures stemmed from missing 'floor_slabs', unrelated to 'resolve_door_positions'. Uncertainty remains whether voids arose from system errors or unobserved prior completions, as inventory checks alone cannot confirm all prerequisites. The rule's validity hinges on reliable tracking, which appears inconsistent in some cases.

## FP03-002

The action **stitch_sheets** was executed with arguments `{"work_order_id": "floor-plan-FP03-training-..."}` in multiple cases, producing **assembled_plan** and consuming 1 remaining_call and 1 work_unit. Immediate effect: `assembled_plan` added to available_outputs. Submission outcomes varied: **publication_accepted** when required outputs (e.g., `floor_slabs`, `door_positions`) were present, but **publication_rejected** otherwise. Hypothesis: `stitch_sheets` succeeds if `east_metric`, `source_sheets`, and `west_metric` are present, but deliverable acceptance depends on subsequent processing (e.g., `trace_rooms`, `resolve_door_positions`) completing required outputs.

## FP03-003

The action `resolve_door_positions` generates `door_positions` but requires additional prerequisites for publication. Successful submission of `complete_model` depends on `walls_with_openings` and `floor_slabs` being present, while wall-related deliverables need only `walls_with_openings`. Evidence shows `door_positions` alone are insufficient for publication acceptance, as seen in cases where deliverables were rejected despite their presence. However, uncertainty remains about specific dependencies in scenarios with incomplete inventory data (e.g., missing `walls_with_openings` or `floor_slabs`). The hypothesis aligns with observed outcomes where publication succeeded only when required outputs were confirmed in inventory, though exceptions or unobserved cases may exist.

## FP03-004

Calibrating the east fragment (`calibrate_east_sheet`) adds `east_metric` to the inventory, consumes 1 work unit, and reduces remaining calls by 1. This action succeeds when `source_sheets` and optionally `west_metric` are present (as in cases R03, R07, R13, R19). However, submission outcomes depend on the required output: **R03** succeeds (door positions delivered) but others fail due to missing deliverables (e.g., `floor_slabs`, `walls_with_openings`, `complete_model`). The hypothesis is that `calibrate_east_sheet` is a prerequisite for assembling the plan (`stitch_sheets`) or resolving door positions (`resolve_door_positions`), but its success alone does not guarantee deliverable acceptance without subsequent steps like `trace_rooms`, `extrude_walls`, or `cut_openings`.

## FP03-005

The action **build_floor_slabs** requires **room_boundaries** and **assembled_plan** as prerequisites to generate **floor_slabs**. This operation consumes **1 work unit** and **1 remaining call**. Immediate effect: **floor_slabs** is added to `available_outputs`. For submissions, **publish** succeeds only if **required_output** (e.g., `floor_slabs` or `complete_model`) is fully present. Rejection occurs when dependencies like **walls_with_openings** or **door_positions** are missing, even if `floor_slabs` exists. Hypothesis: **build_floor_slabs** succeeds if `room_boundaries` and `assembled_plan` are confirmed in pre-call inventory; **publish** succeeds only when all `required_output` artifacts (e.g., `floor_slabs`, `walls_with_openings`) are in `available_outputs`.

## FP03-006

The `trace_rooms` action successfully identified room boundaries by processing the available inputs (`assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, `west_metric`) and added `room_boundaries` to the inventory. This operation consumed 1 work unit and 1 remaining call, with processing status `processing_completed`. The action's prerequisites were satisfied by the pre-existing inventory, which included all required inputs for room boundary detection. Subsequent submissions (e.g., `publish`) relied on this output for deliverables like `floor_slabs`, `complete_model`, or `door_positions`, though acceptance varied based on additional required artifacts.

## FP03-007

The action `split_intersections` successfully produced `split_axes` in all cases, adding it to the inventory and consuming one work unit and one remaining call. This operation was prerequisites for later steps but did not directly fulfill deliverables. Submissions succeeded only when required outputs like `floor_slabs` (R01, R12) or `door_positions` (R03, R11) were confirmed in the inventory. Failures occurred when submissions lacked necessary artifacts (e.g., `walls_with_openings` in R04, R17). The immediate effect of `split_intersections` was deterministic, but deliverable acceptance depended on unexecuted downstream processing (e.g., `cut_openings`, `build_floor_slabs`).

## FP03-008

The action `extract_wall_axes` succeeds when starting_stock includes `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric`, producing `wall_axes` and consuming 1 call/work unit. Submission failures in cases like R06–R19 stem from missing downstream outputs (`floor_slabs`, `door_positions`, `walls_with_openings`), not from `extract_wall_axes` itself. Prerequisites are necessary but not sufficient for deliverable acceptance, which requires subsequent steps (e.g., `resolve_door_positions`, `build_floor_slabs`, `cut_openings`). The one unknown case (prediction: null) aligns with consistent execution but lacks explicit status verification. No counterexamples exist, leaving unobserved cases open.

## FP03-009

The action `build_wall_footprints` produces `wall_footprints` by processing inputs like `assembled_plan`, `wall_axes`, and `split_axes`. It consumes one remaining_call and one work_unit, adding `wall_footprints` to available_outputs. Immediate effect: processing_completed. Submission acceptance depends on full inventory (e.g., `complete_model` requires `floor_slabs`, `walls_with_openings`, and `door_positions`). Hypothesis: `build_wall_footprints` succeeds if `assembled_plan` and `wall_axes` are present, but submission fails without all required outputs like `floor_slabs` or `walls_with_openings`.

## FP03-010

The action `weld_endpoints` successfully produced `wall_network` by joining coincident endpoints into a wall network, consuming 1 work unit and 1 remaining call. Prerequisites included `wall_axes` and other pre-existing outputs like `assembled_plan`, `split_axes`, `east_metric`, and `west_metric` from starting_stock. The immediate effect added `wall_network` to available_outputs, enabling subsequent steps like `cut_openings` or `trace_rooms`. Submissions succeeded only when `required_output` (e.g., `floor_slabs`, `door_positions`) was fully realized in inventory, otherwise rejection occurred due to missing deliverables. Resource costs were consistent: -1 work unit and -1 call per execution. Hypothesis: `weld_endpoints` is a critical enabler for wall network topology, but deliverable acceptance depends on downstream completion of room boundaries, floor slabs, or door positions.

## FP03-011

The action `extrude_walls` requires inputs like `wall_network`, `split_axes`, and `wall_axes` to generate `wall_solids`, consuming one work unit and one call. Immediate effect: `wall_solids` is added to inventory. Submission via `publish` succeeds only if `walls_with_openings` and `door_positions` are present (as in R05/R09/R14/R16/R18), but fails otherwise (R02/R17). Prerequisites include `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric` from starting_stock. Resource costs: remaining_calls and work_units decrement by 1. Submission acceptance depends on full deliverable completeness, not just `wall_solids`.

## FP03-012

The action `cut_openings` requires `wall_solids` and `door_positions` as inputs, producing `walls_with_openings` and consuming 1 work unit and 1 remaining call. When submitting, `publish` succeeds if `walls_with_openings` matches the `required_output`, but fails for `complete_model` without `floor_slabs`. Prerequisites include `wall_solids`, `door_positions`, and `assembled_plan` (via `stitch_sheets`). Resource costs: -1 work unit, -1 call. Immediate effect: adds `walls_with_openings` to inventory. Submission acceptance depends on `required_output` alignment with inventory.

## FP03-013

```markdown
**Action:** `calibrate_west_sheet` with arguments `{"work_order_id": "floor-plan-FP03-training-<case>"}`
**Prerequisites:** Available inputs `east_metric` and `source_sheets` (from starting_stock or prior processing).
**Immediate Effect:** Adds `west_metric` to available_outputs, consumes 1 work unit and 1 remaining call. Processing completes successfully if inputs are present.
**Submission Outcomes:**
- Accepted (R01) when `floor_slabs` (required_output) is present.
- Rejected (R06/R13/R17) due to missing required_output (`door_positions` or `walls_with_openings`) despite `west_metric` being generated.
**Hypothesis:** The action `calibrate_west_sheet` succeeds if `east_metric` and `source_sheets` are present, but submission requires the specific `required_output` (e.g., `floor_slabs`) to be in available_outputs, independent of `west_metric`.
```
