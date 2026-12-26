# L1 Skill Library

## CU11-001

Identified missing prerequisites for install_export leading to candidate_void status. In both cases, required_output 'export_ready' failed due to absence of necessary components (e.g., no 'export_ready' in available_outputs). The action 'install_export' consumed 1 work unit and 1 remaining call, resulting in work_order_ended and candidate_voided=true. Hypothesis: The prerequisite for Export installation (e.g., 'export_ready' not present in available_outputs) caused the candidate_void status, as the required_output was unattainable with current inventory.

## CU11-002

The `install_pdf` action was executed in two cases (CU11-R04 and CU11-R10), resulting in `candidate_void` due to a missing prerequisite. In both cases, the pre-call inventory included `runtime_ready` but lacked `pdf_ready` and other potential dependencies (e.g., `font_ready`, `glyph_ready`, or `text_ready` were present in one case but not all). The action consumed one work unit and reduced remaining calls by one, but the absence of required prerequisites (unspecified in the data) caused irreversible failure. The hypothesis: `install_pdf` requires unmet dependencies (e.g., missing `font_ready` or `layout_ready`) not present in the pre-call `available_outputs`, leading to `candidate_void` and termination of the work order.

## CU11-003

The `install_preview` action was executed in two scenarios where the required output was either `preview_ready` (CU11-R12) or `raster_ready` (CU11-R16). In both cases, the operation status was `candidate_void` due to a `missing_processing_prerequisite`. The immediate effect included decrementing `remaining_calls` by 1 and `work_units` by 1, alongside marking `candidate_voided` and `work_order_ended` as true. The `available_outputs` before the action lacked the required output (`preview_ready` or `raster_ready`), confirming the prerequisite failure. The hypothesis is that the `install_preview` action fails when the required output is not `preview_ready`, as the action does not produce `raster_ready`, leading to `candidate_void` status. Resource costs were minimal (1 work unit and 1 call), and no outputs were added or removed directly by this action.

## CU11-004

The Print component requires `raster_ready` as a prerequisite for installation, not `layout_ready` as initially hypothesized. The counterexample confirms that `print_ready` was successfully installed when `raster_ready` was present, even without `layout_ready`, contradicting the original claim. The failure in the initial case likely stemmed from the absence of `raster_ready` in the available outputs, not `layout_ready`. This clarifies that `raster_ready` is the necessary dependency, while `layout_ready` is not required. Uncertainty remains about whether other dependencies (e.g., `font_ready` or `text_ready`) might also be involved, but the evidence directly supports `raster_ready` as the critical prerequisite.

## CU11-005

The action `install_screen` failed due to missing prerequisites, resulting in `candidate_void` status. In both cases, the required output `screen_ready` (or `text_ready` in CU11-R20) was not present in the available outputs (`font_ready`, `glyph_ready`, `runtime_ready`), triggering irreversible failure. This caused `work_order_ended` to activate, `work_units` to decrease by 1, and `remaining_calls` to reduce by 1. The submission tool `submit_installation` was not used, as the task failed before reaching submission. The hypothesis: `install_screen` requires unmet prerequisites (e.g., `screen_ready` not in `available_outputs`), leading to `candidate_void` and task rejection.

## CU11-006

The action `install_export` was executed with work_order_id `CU11-R01`, adding `export_ready` to available_outputs. Prerequisites included the absence of prior `export_ready` and sufficient resources (1 remaining_call, 1 work_unit). The immediate effect was `processing_completed`, with `export_ready` added and `remaining_calls`/`work_units` decremented. Submission via `submit_installation` later confirmed `publication_accepted` for `export_ready`, fulfilling the required_output. The hypothesis: `install_export` succeeded because `export_ready` was not pre-existing, and resources were available; submission succeeded due to `export_ready` being present in available_outputs at the time of submission.

## CU11-007

The action 'install_font' successfully added 'font_ready' to available_outputs in all cases, requiring prior availability of 'glyph_ready' and 'runtime_ready' (or equivalent starting_stock). It consumed 1 work unit and 1 remaining call each time, with no failures reported. The operation status was consistently 'processing_completed'.

## CU11-008

The action `install_glyph` consistently adds `glyph_ready` to `available_outputs` when executed across diverse work orders (e.g., CU11-R01–R20), provided `work_units` ≥ 1 and `glyph_ready` is not already present. Success depends solely on resource availability and absence of prior installation, not on `runtime_ready` presence. All cases show `processing_completed` status with no inventory conflicts, enabling submission if `glyph_ready` matches `required_output`. One instance had a null prediction, but no contradictions exist. Hypothesis: `install_glyph` reliably produces `glyph_ready` when resources are sufficient and the component is not already installed, independent of other prerequisites.

## CU11-009

The action `install_layout` with argument `work_order_id` successfully added `layout_ready` to available outputs, consuming one remaining call and one work unit. Pre-call inventory confirmed `font_ready`, `glyph_ready`, and `runtime_ready` were present, satisfying prerequisites. Subsequent submissions accepted the deliverable when `layout_ready` was combined with other required outputs (e.g., `export_ready`, `pdf_ready`). The hypothesis: `layout_ready` installation succeeds when `font_ready`, `glyph_ready`, and `runtime_ready` are present, and submission accepts the deliverable if all required outputs (including `layout_ready`) are ready. Resource costs were consistent: -1 remaining_call and -1 work_unit per installation.

## CU11-010

The `install_pdf` action was executed with the argument `work_order_id` set to the respective case ID. This action successfully added `pdf_ready` to `available_outputs`, decreased `remaining_calls` by 1, and consumed 1 work unit. All submissions were accepted, confirming that `pdf_ready` was correctly installed and met the required output for the respective work orders. The hypothesis is that installing `pdf_ready` when it is not already present in `available_outputs` and resources are sufficient (work_units > 0) will result in `processing_completed` and subsequent `publication_accepted` upon submission, provided the required output aligns with the installed component or is independently fulfilled.

## CU11-011

The action `install_preview` was executed with work_order_id `CU11-R11`, adding `preview_ready` to available_outputs. Prerequisites included no prior `preview_ready` and sufficient resources (work_units: 5 → 4, remaining_calls: 7 → 6). The installation succeeded (`processing_completed`), enabling submission via `submit_installation` which was accepted (`publication_accepted`). Hypothesis: Installing Preview when no other components conflict and resources are available ensures success, as evidenced by the added output and accepted submission.

## CU11-012

The action `install_print` succeeds only if `required_output` is `print_ready` and the pre-call inventory includes necessary components (e.g., `font_ready`, `raster_ready`, `runtime_ready`, `text_ready`) inferred from successful cases, though explicit prerequisites are unlisted. Submission accepts `print_ready` if it matches `required_output`, rejecting mismatches (e.g., `glyph_ready`). Counterexamples show failures when `required_output` differs or inventory lacks inferred prerequisites like `raster_ready`. Work units and remaining calls must suffice, but direct dependencies remain uncertain due to unlisted tool requirements.

## CU11-013

The action `install_raster` was executed with work_order_id bindings (CU11-R08, CU11-R13, CU11-R15, CU11-R16). Immediate effect: `raster_ready` was added to `available_outputs`, while `remaining_calls` and `work_units` each decreased by 1. Operation status: `processing_completed`. Prerequisites: active work_order, remaining resources, and absence of `raster_ready` in pre-call inventory. Hypothesis: When `raster_ready` is not present, `install_raster` succeeds, adding it to outputs and consuming 1 call/unit. Confirmed by all cases where `raster_ready` was newly added without failure.

## CU11-014

The action `install_runtime` was executed with argument `work_order_id` for each case, resulting in `processing_completed` with `runtime_ready` added to `available_outputs`. Resource costs included decrementing `remaining_calls` and `work_units` by 1. The hypothesis is that installing Runtime is a prerequisite for subsequent component installations, as it was the first action in all cases, enabling later steps like exporting or font installation. This aligns with the evidence that `runtime_ready` was consistently added before other components, suggesting it is a foundational requirement for the workflow.

## CU11-015

The action `install_screen` was executed with `work_order_id` as the argument, successfully adding `screen_ready` to `available_outputs` and decrementing `remaining_calls` and `work_units` by 1 each. This operation completed without failure, as evidenced by `operation_status: processing_completed` in both cases. Subsequent submissions using `submit_installation` were accepted, confirming `screen_ready` met the required output for work order CU11-R17 and `preview_ready` (from prior steps) met the target for CU11-R11. The hypothesis is that installing `screen_ready` required no prerequisites beyond the initial stock of non-conflicting components (`font_ready`, `glyph_ready`, `layout_ready`, `pdf_ready`, `runtime_ready`), as these were present before the call and no dependencies were explicitly enforced. Resource costs were minimal (1 call, 1 work unit), and the operation did not void the image or trigger irreversible failure.

## CU11-016

The action `install_text` successfully adds `text_ready` to available outputs when executed on work orders with `runtime_ready` present but `text_ready` absent. Prerequisites include `runtime_ready` (confirmed in 7/10 cases) and absence of `text_ready` (all cases). Immediate effects: `text_ready` added, `remaining_calls` and `work_units` each decrease by 1. Hypothesis: `install_text` requires `runtime_ready` and succeeds only if `text_ready` is not already present. Submissions targeting `text_ready` (e.g., CU11-R19) were accepted upon its addition, confirming alignment with required_output.
