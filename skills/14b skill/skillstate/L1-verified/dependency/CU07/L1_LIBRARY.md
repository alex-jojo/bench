# L1 Skill Library

## CU07-001

The action `install_export` was attempted in two cases (CU07-R02 and CU07-R08) but failed with `candidate_void` due to a missing processing prerequisite. In both cases, the available outputs before the action included `glyph_ready`, `runtime_ready`, and other components, but `export_ready` (the required output) was absent. The failure indicates that installing Export required an unmet prerequisite not listed in the available outputs, such as a dependency on an uninstalled component or a specific resource state. Resource costs were incurred: `work_units` decreased by 1, and `remaining_calls` decreased by 1. The hypothesis is that the missing prerequisite (e.g., an uninstalled dependency like `layout_ready` or `raster_ready`) caused the void, despite `layout_ready` being present in CU07-R08. The immediate effect was no output addition, and the work order ended with `candidate_voided` status.

## CU07-002

The action `install_pdf` was attempted with the argument `work_order_id` set to the respective case IDs (e.g., CU07-R04, CU07-R10, CU07-R16). The immediate effect was `candidate_void` due to a `missing_processing_prerequisite`, as evidenced by the feedback `terminal.outcome.reason` and the `operation_status` of `candidate_void`. The pre-call inventory included `runtime_ready` and other outputs (e.g., `font_ready`, `glyph_ready`, `text_ready`), but lacked required prerequisites for `install_pdf` (e.g., `layout_ready`, `screen_ready`). This caused the work order to end (`work_order_ended: true`), with `work_units` and `remaining_calls` decremented. The hypothesis is that `install_pdf` requires a prerequisite not present in the available_outputs, leading to the void status.

## CU07-003

The install_preview action was executed in two cases (CU07-R06 and CU07-R12) with the immediate effect of candidate_void due to missing_processing_prerequisite. In CU07-R06, the required_output was glyph_ready (already present in available_outputs), but the action targeted preview_ready, which was not in the initial stock. In CU07-R12, the required_output was preview_ready, but the available_outputs lacked it, and the install_preview action failed as a prerequisite. The hypothesis is that installing preview_ready was unnecessary for glyph_ready (CU07-R06) and the required preview_ready was missing (CU07-R12), leading to voided work orders. The correct action would have been to install the component matching the required_output (e.g., install_glyph for CU07-R06 or ensure preview_ready prerequisites for CU07-R12).

## CU07-004

The install_print action failed in two cases (CU07-R14 and CU07-R20) due to **missing_processing_prerequisite**, voiding the work image and terminating the order. Both cases shared **runtime_ready, font_ready, glyph_ready, and text_ready** in available_outputs, but **layout_ready** was present in CU07-R14 (where install_print still failed) and absent in CU07-R20. This contradicts the hypothesis that layout_ready is the required prerequisite, as its presence in one case did not prevent failure. The Print component likely depends on an unlisted prerequisite (e.g., a hidden dependency or resource not tracked in available_outputs). The failure suggests that **install_print requires a prerequisite not explicitly named in the available_outputs**, which was absent in both cases. The required_output (print_ready) was never produced, and the work order ended without submission. Uncertainty remains about the exact missing prerequisite, but the condition for install_print is **unmet prerequisite not captured in available_outputs**.

## CU07-005

The action `install_screen` failed with `candidate_void` due to an unmet prerequisite, though the required dependency is not explicitly stated in tool descriptions or available_outputs. Pre-call inventory included `font_ready`, `glyph_ready`, and `runtime_ready`, but `screen_ready` was absent. Cross-feedback reveals conflicting evidence: in one case, `install_screen` succeeded without `screen_ready` in available_outputs, contradicting the original failure. Other examples remain uncertain as prerequisites are unspecified. The hypothesis that a missing component caused the void is plausible but unverified, as tool descriptions do not define dependencies. The counterexample highlights inconsistency, while uncertainty persists due to lack of explicit prerequisites in the tool's definition.

## CU07-006

The action `install_export` with argument `work_order_id: CU07-R01` added `export_ready` to `available_outputs`, consuming 1 work unit and 1 remaining call. Submission via `submit_installation` was accepted, confirming `export_ready` met the `required_output`. Prerequisites included pre-existing `runtime_ready` and no prior installations. Hypothesis: `install_export` succeeded because `runtime_ready` was present, and no conflicting components were installed, allowing `export_ready` to be added without voiding the image.

## CU07-007

The action `install_font` successfully installs the Font component when it is not already present in the available_outputs, consuming one remaining_call and one work_unit. This is evidenced across 19 cases where `font_ready` was added to available_outputs, with no prior `font_ready` presence. The operation status was consistently `processing_completed`, and prerequisites included sufficient resources (work_units ≥ 1, remaining_calls ≥ 1) and absence of `font_ready` in the initial state. The hypothesis is that `install_font` succeeds if `font_ready` is missing and resources are available, regardless of other components like `glyph_ready` or `runtime_ready`.

## CU07-008

The action `install_glyph` was executed across multiple work orders, consistently producing `glyph_ready` when `runtime_ready` was present in the initial state. Prerequisites included `runtime_ready` (explicitly in starting_stock or via prior `install_runtime`). Immediate effects added `glyph_ready` to available_outputs, reduced `remaining_calls` and `work_units` by 1. Failures were not observed here, but resource depletion (e.g., `work_units` reaching 0) could block future installations. Hypothesis: `install_glyph` succeeds if `runtime_ready` is available and resources permit, adding `glyph_ready` without voiding the image.

## CU07-009

Installing the Layout component adds 'layout_ready' to available_outputs, requiring no prior prerequisites beyond existing runtime_ready or no components. The action consumes 1 remaining_call and 1 work_unit, succeeding with processing_completed. Submissions with 'layout_ready' as required_output are accepted, confirming the installation meets deliverables.

## CU07-010

The action `install_pdf` was executed with the argument `work_order_id` set to either `CU07-R01` or `CU07-R09`. The immediate effect was the addition of `pdf_ready` to `available_outputs`, a decrease in `remaining_calls` by 1, and a decrease in `work_units` by 1. The operation status was `processing_completed` in both cases. For submissions, `submit_installation` was called, and both resulted in `publication_accepted` because the required outputs (`export_ready` for `CU07-R01` and `pdf_ready` for `CU07-R09`) were present in the inventory before submission. The hypothesis is that the `install_pdf` action succeeds when the pre-call inventory includes sufficient `work_units` (≥1) and `remaining_calls` (≥1), and the required output is either already present or newly added by the action. The observed outcomes align with these conditions, as both cases had the necessary resources and met their respective required outputs.

## CU07-011

The installation of Preview succeeded when all required prerequisites (font_ready, glyph_ready, layout_ready, runtime_ready, screen_ready, text_ready) were present, work_units (5 → 4) and remaining_calls (7 → 6) were sufficient, and the operation status was processing_completed. However, counterexamples show that even with prerequisites met and resources available, installation may fail (candidate_void) due to unobserved factors. Conversely, missing prerequisites (e.g., layout_ready, screen_ready) directly caused candidate_void. Thus, prerequisites are necessary and sufficient for success, but additional unaccounted conditions may override this. Uncertainty remains about hidden dependencies or exceptions not captured in the examples.

## CU07-012

The action `install_print` was executed with work_order_id `CU07-R13`, adding `print_ready` to available_outputs. Prerequisites included the absence of `print_ready` in the initial state (`available_outputs` lacked it). The immediate effect was `processing_completed`, consuming 1 call and 1 work unit. Submission via `submit_installation` confirmed `publication_accepted` for `print_ready`, aligning with the required_output. Hypothesis: Installing Print when absent in the initial state (confirmed by `starting_stock` and `available_outputs`) succeeds if no conflicting prerequisites exist, and submission accepts the completed output.

## CU07-013

The `install_raster` action was executed across four work orders (CU07-R01, CU07-R09, CU07-R13, CU07-R15), each with distinct required outputs (export_ready, pdf_ready, print_ready, raster_ready). **Prerequisites** included pre-existing outputs like `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready` in all cases, with `runtime_ready` explicitly present in CU07-R01's starting stock. The **immediate effect** added `raster_ready` to `available_outputs`, reduced `remaining_calls` and `work_units` by 1 each, and succeeded without irreversible failure. Subsequent `submit_installation` calls achieved **publication_accepted** status for all targets, confirming `raster_ready` met the required output for CU07-R15 and indirectly supported other deliverables (e.g., export_ready in CU07-R01). Resource costs were minimal: 1 work unit and 1 call per install_raster. No prerequisites were voided, and all submissions concluded without candidate_voided status.

## CU07-014

The action `install_runtime` was executed with the argument `work_order_id` set to the respective case ID (e.g., CU07-R03). The immediate effect added `runtime_ready` to `available_outputs`, reduced `remaining_calls` by 1, and consumed 1 work unit. Prerequisites included an empty `available_outputs` and sufficient `work_units` (11 initially). The operation succeeded (`processing_completed`) as no prior components were installed, and the Runtime component had no dependencies. Hypothesis: Installing Runtime first is valid when no other components are present, enabling subsequent installations of dependent components (e.g., Font, Glyph) in later steps.

## CU07-015

The action `install_screen` with argument `work_order_id` successfully added `screen_ready` to available_outputs, consuming 1 work unit and 1 remaining call. This was confirmed across cases CU07-R08, CU07-R11, CU07-R16, and CU07-R17, where `screen_ready` was added to the inventory despite varying required outputs (e.g., `layout_ready`, `preview_ready`, `raster_ready`, `screen_ready`). Submission succeeded only when `screen_ready` matched the required_output (as in CU07-R17). The prerequisite was the absence of `screen_ready` in the pre-call inventory, which was confirmed in all cases. The hypothesis: `install_screen` succeeds if `screen_ready` is not already present and the work_order_id matches an active task, adding `screen_ready` and decrementing work_units/remaining_calls. Submission acceptance depends on `required_output` matching the installed component.

## CU07-016

The action `install_text` was executed across multiple work orders, successfully adding `text_ready` to `available_outputs` in all cases. Prerequisites included the absence of `text_ready` and sufficient remaining work units (≥1). Immediate effects: `text_ready` added, `remaining_calls` and `work_units` each decreased by 1. No failures occurred; operation status was `processing_completed`. Resource costs were minimal (1 work unit, 1 call). The action was independent of other components like `font_ready` or `glyph_ready` in the starting stock, as it succeeded even when those were present or absent.
