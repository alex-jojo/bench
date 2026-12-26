# L1 Skill Library

## CU03-001

The action `install_export` with work_order_id `CU03-R02` resulted in `candidate_void` due to a missing prerequisite. Pre-call inventory confirmed `available_outputs` included `font_ready`, `glyph_ready`, and `runtime_ready`, but `export_ready` was absent. The installation failed because `export_ready` is a required_output, and its absence triggered `missing_processing_prerequisite`. Resource costs included `-1 work_units` and `-1 remaining_calls`. The hypothesis: `candidate_void` occurs when `export_ready` is not in `available_outputs` and the action is executed without prior completion of its dependencies.

## CU03-002

The action `install_pdf` voids the candidate when `layout_ready` is absent, as seen in consistent cases where `pdf_ready` was unachievable. Counterexamples show `install_pdf` succeeded when `layout_ready` was present, even with `raster_ready` absent, contradicting the hypothesis that either dependency's absence alone causes voiding. This confirms `layout_ready` is a necessary prerequisite, but uncertainty remains about whether `raster_ready` is also required or if other unobserved factors influence success. The evidence does not resolve whether `raster_ready` is a strict dependency or merely a present but non-critical component in some cases.

## CU03-003

The install_preview action was attempted in four cases (CU03-R06, CU03-R08, CU03-R12, CU03-R16), each with different required_outputs (glyph_ready, layout_ready, preview_ready, raster_ready). The immediate effect was **candidate_void** due to **missing_processing_prerequisite**, as the available_outputs before the action did not include necessary components for Preview installation. For example, in CU03-R12, available_outputs included font_ready, glyph_ready, runtime_ready, and text_ready, but not layout_ready or raster_ready, which may be prerequisites for Preview. The action consumed one work unit and reduced remaining_calls by 1. The work_order_ended flag was set to true, and candidate_voided was marked as true. The failure indicates that Preview installation requires unmet dependencies, likely components not present in the starting_stock (e.g., layout_ready, raster_ready, or others). The hypothesis is that **install_preview requires prerequisites not included in the starting_stock**, leading to **candidate_void** when executed without them.

## CU03-004

The action `install_screen` failed with status `candidate_void` due to a missing processing prerequisite. Pre-call inventory showed `available_outputs` included `font_ready`, `glyph_ready`, and `runtime_ready` (but not `screen_ready`), yet the required prerequisite for `install_screen` was unmet. This suggests a dependency on an unlisted or uninstalled component, as `screen_ready` was not produced despite `runtime_ready` being present. The operation consumed 1 work unit and 1 remaining call, ending the work order. The hypothesis: `install_screen` requires an unmentioned prerequisite (e.g., `layout_ready` or `preview_ready`) not present in the initial `available_outputs`, leading to `candidate_void`.

## CU03-005

The action **install_export** succeeds only when **export_ready** is absent from **available_outputs** and no conflicting components are present, as evidenced by the successful addition of **export_ready** and reduced resources. The counterexample contradicts this by showing **export_ready** excluded from **available_outputs** yet resulting in **candidate_void**, suggesting unobserved conflicts or resource limits (e.g., insufficient **work_units** or **release_candidates**). Prerequisites are fulfilled if **export_ready** is absent, but the counterexample implies additional, unspecified conditions may be required. Required_output **export_ready** is distinct from inputs, and its acceptance depends on installation success, not prior state. Uncertainty remains about the counterexample’s validity due to conflicting inventory claims and potential unaccounted resource constraints.

## CU03-006

The action `install_font` with argument `work_order_id` successfully added `font_ready` to `available_outputs` in all cases, consuming one work unit and one remaining call. Prerequisites included the absence of `font_ready` in the pre-call inventory and sufficient `work_units` (≥1). No failures were recorded, as all operations completed processing. The hypothesis is that installing Font succeeds when it is not already present and resources are available, leading to `font_ready` being added without voiding the image.

## CU03-007

The action `install_glyph` was executed across 20 cases, successfully adding `glyph_ready` to available_outputs in all instances. Prerequisites included a valid work_order with `install_glyph` as the target, and the absence of prior glyph installation. Immediate effects: `glyph_ready` was added, remaining_calls decreased by 1, and work_units decreased by 1. No failures occurred; operation_status was `processing_completed` in all cases. The presence of `runtime_ready` in starting_stock varied but did not affect the outcome. The hypothesis: `install_glyph` requires an active work_order with no prior glyph installation, and its success depends on available resources (work_units) and correct tool invocation.

## CU03-008

The action `install_layout` with argument `work_order_id` successfully added `layout_ready` to available_outputs, consuming one work unit and one remaining call in all cases. Immediate effects included `layout_ready` being added, with no removals or failures. Submissions for work orders like CU03-R01 (targeting `export_ready`), CU03-R07 (targeting `layout_ready`), and CU03-R09 (targeting `pdf_ready`) were accepted post-installation, confirming that `layout_ready` satisfied prerequisites for those deliverables. Resource costs were consistent: one work unit and one call deducted per installation. No inventory conflicts or voids occurred, as `layout_ready` was not pre-existing in the starting_stock of these cases.

## CU03-009

The action `install_pdf` successfully added `pdf_ready` to available outputs, consuming one work unit and one remaining call. This was confirmed in both cases CU03-R01 and CU03-R09, where the installation completed without failure. The submission for `pdf_ready` (CU03-R09) and `export_ready` (CU03-R01) was accepted, though the latter’s required_output (`export_ready`) was not directly produced by `install_pdf`. The hypothesis is that `pdf_ready` was sufficient for the deliverable in CU03-R01, possibly due to an unrecorded dependency or a data discrepancy, while `install_pdf` correctly fulfilled `pdf_ready` in CU03-R09. Resource costs were consistent: one work unit and one call deducted. No inventory conflicts or prerequisites were reported, and the operation status was `processing_completed` in both cases.

## CU03-010

The action `install_preview` was executed with `work_order_id` CU03-R11, adding `preview_ready` to `available_outputs` and consuming 1 work unit and 1 remaining call. Prior to the call, `available_outputs` included font_ready, glyph_ready, raster_ready, runtime_ready, and screen_ready, confirming no prior Preview installation. The submission of `preview_ready` via `submit_installation` succeeded, as `preview_ready` was present in `available_outputs` at submission. The hypothesis: `install_preview` succeeded because `available_outputs` lacked `preview_ready` pre-installation, and submission succeeded due to `preview_ready` being present post-installation. Resource costs were 1 work unit and 1 call. No prerequisites were explicitly invalidated, and no hidden acceptance rules were triggered.

## CU03-011

The action `install_print` with argument `work_order_id` successfully added `print_ready` to available outputs in both cases, consuming one work unit and one remaining call. In **CU03-R13**, submission was accepted after installation, confirming `print_ready` met the required_output. The hypothesis: **When `print_ready` is present in available_outputs, submission via `submit_installation` yields `publication_accepted`**, as evidenced by the accepted outcome in CU03-R13. Resource costs were consistent (−1 work unit, −1 remaining call), and no prerequisites were invalidated. The shared condition across cases was the absence of prior `print_ready` and the presence of other components (`font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`).

## CU03-012

The action `install_raster` successfully adds `raster_ready` to available outputs, consuming one remaining call and one work unit. This was confirmed across 8 cases, with prerequisites including `runtime_ready` (present in 4 cases) or no prior outputs (4 cases). Submissions post-installation (`submit_installation`) were accepted when `raster_ready` matched the required_output. Immediate effects included `raster_ready` added to available_outputs, with no removals. Resource costs: remaining_calls decreased by 1, work_units decreased by 1. Hypothesis: `install_raster` succeeds if `runtime_ready` is present (or absent, depending on starting_stock) and work_units ≥1, producing `raster_ready` which satisfies required_output when submitted.

## CU03-013

The action `install_runtime` with argument `work_order_id` successfully adds `runtime_ready` to available_outputs, consuming 1 work unit and 1 remaining call. All cases confirm this effect, with submissions later accepted once the required_output (e.g., `export_ready`, `font_ready`) is present, though `runtime_ready` alone does not satisfy the target. Immediate_effect shows processing_completed with `runtime_ready` added, and submissions succeed when the required_output is in available_outputs, which may require additional installations beyond Runtime. Hypothesis: `install_runtime` succeeds when the image has no prior outputs, and submissions are accepted only when the specific required_output is ready, independent of `runtime_ready`.

## CU03-014

The action `install_screen` successfully adds `screen_ready` only when `screen_ready` is the required output and no prior voids exist, with sufficient work units. Counterexamples show failures when `screen_ready` isn't added despite the required output, indicating prerequisites like inventory state or resource allocation may also be critical. The hypothesis is partially supported but uncertain due to conflicting outcomes when required_output aligns but installation still voids, suggesting unobserved dependencies or inventory conflicts.

## CU03-015

The action `install_text` with argument `work_order_id` successfully added `text_ready` to available outputs, consuming 1 work unit and reducing remaining_calls by 1. Immediate effects included `text_ready` being added to all cases (e.g., CU03-R01–R20), with no removals or failures. Submissions (e.g., CU03-R01, R07, R09, R19) succeeded when `required_output` matched the installed component (e.g., `export_ready`, `layout_ready`, `pdf_ready`, `text_ready`). Prerequisites: `runtime_ready` or empty starting_stock allowed installation; no prior `text_ready` was required. Hypothesis: `install_text` succeeds if `runtime_ready` is present or starting_stock is empty, and submission accepts if `required_output` is in available_outputs. Resource costs: 1 work_unit and 1 remaining_call per install.
