# L1 Skill Library

## CU09-001

The `install_export` action was attempted with work_order_id as the argument, but it resulted in a `candidate_void` status due to a missing processing prerequisite. Before the call, the available_outputs included `glyph_ready` and `runtime_ready` (in CU09-R02) or additional outputs like `font_ready`, `layout_ready`, and others (in CU09-R08), but `export_ready` was not present. The operation consumed one work unit and reduced remaining_calls by one, but the work_order_ended flag was set to true, indicating the order was voided. The failure was attributed to missing prerequisites, likely unmet dependencies required for `export_ready` (e.g., missing `font_ready`, `layout_ready`, or other components not in the starting_stock). The hypothesis is that `install_export` requires specific pre-installed components (e.g., `font_ready`, `layout_ready`) that were absent in the initial state, leading to the irreversible failure.

## CU09-002

The action `install_pdf` was executed in two cases (CU09-R04 and CU09-R10) with the same immediate effect: **candidate_void**. In both instances, the prerequisite `pdf_ready` was absent from `available_outputs` before the call, violating the rule that installing a component requires it to be missing (not already present). This triggered irreversible failure, ending the work order and reducing `work_units` by 1 and `remaining_calls` by 1. The `available_outputs` in CU09-R10 (before the call) lacked `pdf_ready`, which was the required output for that case, directly causing the void. The hypothesis: **absence of `pdf_ready` in `available_outputs` before `install_pdf` predicts `candidate_void` status**, as the operation cannot proceed without its prerequisite being unmet. Resource costs were incurred (1 work unit, 1 remaining call), but no outputs were added or removed (the image was voided).

## CU09-003

The action 'install_preview' failed with a 'candidate_void' status because the required prerequisite for Preview installation was missing. The available_outputs before the call included runtime_ready, font_ready, glyph_ready, and text_ready, but none of these satisfied the indirect dependency needed for Preview. The work_order_ended and candidate_voided flags were set, consuming one work unit and reducing remaining_calls by one. The immediate effect was no new outputs added, and the operation was marked as irreversible. This outcome aligns with the feedback 'missing_processing_prerequisite,' confirming that the installation could not proceed without an unmet dependency.

## CU09-004

The action `install_print` was attempted but resulted in `candidate_void` due to a missing prerequisite. Pre-call inventory included `glyph_ready`, `font_ready`, `layout_ready`, `runtime_ready`, and `text_ready`, but the Print component likely required an unmet dependency (e.g., a specific runtime version or another component not in available_outputs). This caused irreversible failure, ending the work order, reducing remaining calls by 1, and consuming 1 work unit. The hypothesis is that the Print installation failed because its prerequisites (not explicitly listed in available_outputs) were absent, despite runtime_ready being present. Immediate effect: `candidate_voided` set to true, `work_order_ended` true, and `available_outputs` removed post-void.

## CU09-005

The action `install_raster` was executed with `work_order_id` as the argument, but it resulted in `candidate_void` due to a missing prerequisite. Before the call, the inventory included `runtime_ready` and other components like `font_ready`, `glyph_ready`, and `text_ready` (varied by case), but `raster_ready` was absent. The required output `raster_ready` was not present, violating the dependency rule that installation voids the image if prerequisites are unmet. The operation consumed 1 work unit and 1 remaining call, ending the work order (`work_order_ended: true`). The hypothesis is that the absence of `raster_ready` in `available_outputs` caused the `missing_processing_prerequisite` failure, as the installation requires it to be already present or installable without prior dependencies. The submission tool `submit_installation` was not triggered, as the installation failed irreversibly.

## CU09-006

The action `install_screen` was executed with work_order_id `CU09-R18`, but it failed with `candidate_void` due to a `missing_processing_prerequisite`. Before the call, the available_outputs included `font_ready`, `glyph_ready`, and `runtime_ready` (from starting_stock), but `screen_ready` was absent. The operation consumed 1 work unit and reduced remaining_calls by 1, ending the work order. The failure suggests a prerequisite (not explicitly listed in tool definitions) was unmet, possibly an implicit dependency or an invalid installation attempt on an already-voided image. The immediate effect added `candidate_voided` to the state and removed `screen_ready` from the deliverable, though it was never present. No outputs were explicitly added or removed beyond state flags.

## CU09-007

The action `install_export` was executed with work_order_id `CU09-R01`, adding `export_ready` to available_outputs. Resource costs included -1 remaining_call and -1 work_unit. Immediate effect: `export_ready` was added, confirming the Export component installation completed successfully. Hypothesis: The operation succeeded because `export_ready` was absent in pre-call inventory, and sufficient work_units (6) and remaining_calls (8) were available to execute the install. No prerequisites were violated, and the action aligned with the required_output `export_ready`.

## CU09-008

The action `install_font` with argument `work_order_id` successfully added `font_ready` to available_outputs in all cases, consuming 1 remaining_call and 1 work_unit each time. The operation status was `processing_completed` across all 19 cases, regardless of initial conditions (e.g., presence of `runtime_ready` or `glyph_ready`). Immediate_effect confirmed no removals, only additions of `font_ready`. Hypothesis: When `font_ready` is not already present and resources (work_units ≥1, remaining_calls ≥1) are available, `install_font` succeeds, adding `font_ready` to available_outputs. Submissions accepted when `font_ready` matched required_output, though unrelated components (e.g., `export_ready`, `layout_ready`) were sometimes present in the image.

## CU09-009

The action 'install_glyph' successfully added 'glyph_ready' to available_outputs across all cases, consuming one remaining_call and one work_unit each time. Prerequisites included the presence of 'runtime_ready' in the initial state (either pre-existing or installed via 'install_runtime' in some cases). No conflicts or missing prerequisites were recorded, as the operation completed without failure. Submissions targeting 'glyph_ready' were accepted once the component was installed, confirming the immediate effect of the action. The hypothesis is that 'install_glyph' requires 'runtime_ready' to be present and no other components to be missing, as evidenced by the consistent addition of 'glyph_ready' and the absence of irreversible failures.

## CU09-010

The action `install_layout` was executed across multiple work orders, adding `layout_ready` to `available_outputs` each time. Prerequisites included the absence of `layout_ready` in the initial `available_outputs` (confirmed by starting_stock descriptions). Immediate effects: `layout_ready` was added, `remaining_calls` decreased by 1, and `work_units` decreased by 1. All installations succeeded (`processing_completed`), and subsequent submissions using `submit_installation` were accepted (`publication_accepted`). Resource costs were consistent: 1 call and 1 work unit per install. The hypothesis: `install_layout` succeeds when `layout_ready` is not already present, and resources are sufficient (work_units ≥ 1, remaining_calls ≥ 1).

## CU09-011

The `install_pdf` action succeeds only when `font_ready`, `glyph_ready`, `layout_ready`, and `runtime_ready` are all present in `available_outputs` before execution. The counterexample confirms that missing `layout_ready` causes `candidate_void`, invalidating the hypothesis that other components alone suffice. Resource costs and submission acceptance depend on prerequisite fulfillment. Uncertainty remains about whether other components (e.g., `text_ready`) might also be indirectly required in unobserved cases.

## CU09-012

The `install_preview` action requires `screen_ready` as a prerequisite, as evidenced by the counterexample where its absence caused `candidate_void`. While the initial hypothesis included `font_ready`, `glyph_ready`, `runtime_ready`, `screen_ready`, and `text_ready` as enabling factors, the counterexample clarifies that `screen_ready` is critical. Other components like `font_ready` and `text_ready` may be present but are not sufficient on their own. The presence of `screen_ready` in the first case allowed `install_preview` to succeed, validating its necessity. The revised rule emphasizes that `screen_ready` must be available for `install_preview` to complete without voiding the image.

## CU09-013

The action `install_print` was executed with work_order_id `CU09-R13`, adding `print_ready` to available_outputs while decrementing `remaining_calls` (from 7 to 6) and `work_units` (from 5 to 4). This succeeded because `print_ready` was not already present, and prerequisites (no explicit dependencies listed) were met. Subsequent `submit_installation` confirmed `publication_accepted`, as `print_ready` fulfilled the required_output. The hypothesis: `install_print` succeeds when `print_ready` is absent and resources permit, with submission succeeding if `print_ready` is present in available_outputs at submission time.

## CU09-014

The action `install_raster` with argument `work_order_id` successfully added `raster_ready` to `available_outputs`, decrementing `remaining_calls` and `work_units` by 1 each. Prerequisites included absence of `raster_ready` and sufficient resources (work_units ≥1, remaining_calls ≥1). Immediate effect: `raster_ready` was added, enabling submission of the required output. Submissions in both cases (`CU09-R13`/`CU09-R15`) were accepted after installation, confirming `raster_ready` met the target. No conflicts or voids occurred, as pre-call inventory lacked `raster_ready` and resources were sufficient.

## CU09-015

The action 'install_runtime' was executed across all cases, adding 'runtime_ready' to available_outputs while consuming one remaining_call and one work_unit. This prerequisite installation enabled subsequent submissions of required outputs (e.g., export_ready, font_ready, etc.) which were accepted upon submission. The immediate effect was processing_completed with 'runtime_ready' added, and no inventory conflicts or failures were recorded. The hypothesis is that 'install_runtime' is a universal prerequisite for all work orders, and its successful execution unlocks the required_output for submission, leading to publication_accepted when all dependencies are met.

## CU09-016

The action `install_screen` successfully adds `screen_ready` only when `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are present in `available_outputs`, consuming one work unit and one remaining call. The counterexample failed because `text_ready` was absent, leading to `candidate_void` despite the action execution. Prerequisites are necessary but not sufficient alone; `layout_ready` may be optional. Resource costs remain consistent. Publication acceptance depends on `required_output` matching the submission tool's target. Uncertainty persists about `layout_ready`'s role, as its absence in the counterexample did not prevent the void, but its presence in other cases may not be mandatory.

## CU09-017

The action `install_text` with argument `work_order_id` successfully added `text_ready` to available_outputs in all cases, consuming 1 remaining_call and 1 work_unit each. Submissions in cases CU09-R11, CU09-R17, and CU09-R19 achieved `publication_accepted` when `text_ready` (or other required outputs) were present. Prerequisites included valid work_order_ids and sufficient resources (work_units ≥1). The hypothesis: `text_ready` installation succeeds if `runtime_ready` and other base components are preloaded, and work_units are available, leading to `publication_accepted` when required_output matches available_outputs.
