# L1 Skill Library

## CU02-001

The action `install_export` with work_order_id `CU02-R02` failed with status `candidate_void` due to a missing prerequisite. Pre-call inventory included `glyph_ready`, `raster_ready`, and `runtime_ready`, but `export_ready` required a dependency not present (e.g., `layout_ready` or `print_ready`). The operation consumed 1 work unit and 1 remaining call, ending the work order. Hypothesis: The Export component requires a prerequisite not in the starting_stock (`runtime_ready` alone is insufficient). Submission via `submit_installation` was not attempted, as the required output `export_ready` was never produced.

## CU02-002

The action `install_pdf` was attempted in two scenarios but resulted in `candidate_void` due to missing prerequisites. In **CU02-R04**, the required output was `font_ready`, yet the `install_pdf` action was executed, violating the dependency chain (PDF likely depends on Font, which was not installed). In **CU02-R10**, `install_pdf` was correct for `pdf_ready`, but the available outputs lacked dependencies (e.g., `font_ready` or `text_ready`), causing failure. The immediate effect was `candidate_void`, ending the work order, reducing `work_units` by 1, and decrementing `remaining_calls` by 1. The pre-call inventory confirmed no presence of required prerequisites, aligning with the `missing_processing_prerequisite` feedback. The hypothesis: `install_pdf` succeeds only if `font_ready` and `runtime_ready` are present, but both cases lacked this, leading to voided processing.

## CU02-003

The install_preview action failed due to a missing prerequisite, as the required_output (e.g., glyph_ready, layout_ready, etc.) was not present in available_outputs. This caused the operation_status to be 'candidate_void', ending the work order and decrementing remaining_calls and work_units. The hypothesis is that the absence of the required_output (specific to each case) directly triggered the 'missing_processing_prerequisite' failure, as the installation of Preview depends on the presence of its specific target output.

## CU02-004

The action `install_print` failed due to a missing prerequisite, but the hypothesis that `raster_ready` was the cause is contradicted by a counterexample where `raster_ready` was present yet `install_print` still caused `candidate_void`. This suggests `raster_ready` is not a prerequisite for `install_print`, but another unobserved dependency may be missing. The original case lacked `raster_ready` (a required_output for a different task), while the counterexample had it but still failed, indicating a separate prerequisite is necessary for `install_print`. The uncertainty lies in identifying the exact missing component required for `install_print`, as both scenarios show failure under different inventory conditions.

## CU02-005

The `install_screen` action was attempted in two cases (CU02-R18 and CU02-R20), both resulting in **candidate_void** due to a **missing_processing_prerequisite**. Pre-call inventory showed `runtime_ready` was present, but neither case included required dependencies for `screen_ready` (e.g., `layout_ready` or `preview_ready`), which are not explicitly listed in available_outputs. The action consumed 1 work unit and 1 remaining call, ending the work order. The failure suggests a dependency on unmet prerequisites, such as missing components like `layout_ready` or `preview_ready`, which are not present in the starting_stock or available_outputs. The hypothesis: **`install_screen` requires unlisted prerequisites (e.g., `layout_ready` or `preview_ready`) not present in the initial inventory, causing the operation to void the image.**

## CU02-006

The action `install_export` was executed with work_order_id `CU02-R01`, adding `export_ready` to available_outputs. Pre-call inventory confirmed absence of `export_ready` but presence of other components (font_ready, glyph_ready, etc.). Resource costs: remaining_calls decreased by 1, work_units by 1. Submission later accepted `export_ready` as required_output. Hypothesis: `install_export` succeeds when `export_ready` is not already present and work_units ≥ 1, with no conflicting prerequisites. Immediate_effect: `export_ready` added, no removals; processing_completed status.

## CU02-007

The `install_font` action successfully added `font_ready` to the available outputs in all cases, consuming one work unit and one remaining call each time. This action did not require any prior components to be present, as evidenced by cases where `runtime_ready` or other outputs were already available. The immediate effect was the addition of `font_ready` without removals or failures. The hypothesis is that `install_font` succeeds when `font_ready` is not already present, as no prerequisite conflicts were recorded. Subsequent submissions using `submit_installation` confirmed acceptance when the required output (e.g., `font_ready`) was present.

## CU02-008

The action `install_glyph` successfully added `glyph_ready` to the available outputs in all cases, consuming one remaining call and one work unit each time. This installation was performed regardless of whether the initial image already contained `runtime_ready` or not, as evidenced by the consistent addition of `glyph_ready` and the decrement of resources. No failures were recorded, and the operation status was `processing_completed` across all instances. Subsequent submissions in related cases (e.g., `submit_installation`) achieved `publication_accepted` when all required outputs were met, indicating that `glyph_ready` was a necessary component for deliverables like Export, Font, Layout, PDF, Preview, Print, Raster, Screen, and Text installations. The immediate effect of `install_glyph` was deterministic, with no dependency on prior installations beyond the initial stock state.

## CU02-009

The `install_layout` action was executed across multiple work orders (e.g., CU02-R01, CU02-R07, CU02-R09, etc.), with consistent prerequisites: the supplied image lacked `layout_ready` in starting_stock, and no prior installation of Layout. The immediate effect added `layout_ready` to `available_outputs`, consumed 1 work unit, and reduced `remaining_calls` by 1. All attempts succeeded (`processing_completed`), with no evidence of missing prerequisites or resource depletion. Subsequent submissions (e.g., `submit_installation`) were accepted once required outputs (e.g., `export_ready`, `pdf_ready`) were met, confirming that Layout installation was a valid intermediate step. Resource costs were minimal (1 work unit, 1 call), and no conflicts arose from overlapping installations.

## CU02-010

The action `install_pdf` with argument `work_order_id` was executed, adding `pdf_ready` to `available_outputs`, decrementing `remaining_calls` and `work_units` by 1. Immediate effect: `pdf_ready` added, no removals. Submission via `submit_installation` confirmed `publication_accepted` for `pdf_ready` in CU02-R09 and `export_ready` in CU02-R01 (via prior `install_export`). Prerequisites: pre-call `available_outputs` included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, `text_ready`, and sufficient `work_units` (6) and `remaining_calls` (8). Hypothesis: The presence of required resources and uninstalled `pdf_ready` predicted `processing_completed` and subsequent `publication_accepted` when `pdf_ready` matched `required_output`.

## CU02-011

The action `install_preview` successfully adds `preview_ready` to available_outputs only when `preview_ready` is absent from the inventory and the work_order_id matches the current task. Submission via `submit_installation` is accepted if `preview_ready` is present post-installation. Counterexamples show that if `preview_ready` is missing or the operation_status is `candidate_void`, submission fails. The necessary condition is the absence of `preview_ready` in pre-call inventory and valid work_order_id; its presence or void status invalidates the installation. Resource costs (1 work unit, 1 call) and remaining_calls are consistent across cases, but uncertainty remains about whether other unobserved factors (e.g., work_order_id mismatches) could also trigger voids.

## CU02-012

The action `install_print` with argument `work_order_id: CU02-R13` added `print_ready` to available_outputs, reduced remaining_calls by 1 and work_units by 1, achieving `processing_completed`. Subsequent `submit_installation` confirmed `publication_accepted` after verifying `print_ready` in available_outputs. The hypothesis: pre-call inventory (`glyph_ready`, `raster_ready`, `runtime_ready`) and valid `install_print` execution enabled successful processing and submission, aligning with required_output `print_ready`.

## CU02-013

install_raster requires runtime_ready in available_outputs, adding raster_ready, consuming one work unit and one remaining call, and succeeding if prerequisites are met. Immediate effect: raster_ready is added to available_outputs, remaining_calls and work_units decrease by 1. Prerequisites confirmed via available_outputs containing runtime_ready (present in all successful cases).

## CU02-014

The action `install_runtime` was executed across multiple work orders (e.g., CU02-R01 to CU02-R19), each targeting a distinct required output (e.g., `export_ready`, `font_ready`). **Prerequisites**: All started with an empty `available_outputs` and 11 work units. **Immediate effect**: `runtime_ready` was added to `available_outputs`, consuming 1 remaining call and 1 work unit (status: `processing_completed`). **Hypothesis**: Installing `Runtime` is a universal prerequisite for subsequent component installations, as it was the first action in all cases, enabling later submissions (e.g., `submit_installation` with `publication_accepted`). Resource costs were consistent (1 call, 1 work unit), and no conflicts arose from overlapping installations.

## CU02-015

The action `install_screen` was executed with the argument `work_order_id` set to the respective case IDs (CU02-R11, CU02-R16, CU02-R17), adding `screen_ready` to `available_outputs` and decrementing `remaining_calls` and `work_units` by 1 each. The installation succeeded in all cases, as evidenced by `operation_status: processing_completed` and `screen_ready` being added. For submissions, `submit_installation` was accepted when the required_output (`preview_ready` in CU02-R11, `screen_ready` in CU02-R17) was present in `available_outputs`, even if other components (e.g., `screen_ready` in CU02-R11) were also installed. The hypothesis is that `install_screen` succeeds when prerequisites (e.g., `runtime_ready` in CU02-R16) are already present, and the required_output is fulfilled either by prior installation or the current action. Resource costs were consistent: 1 call and 1 work unit consumed per installation. No inventory conflicts arose, as `screen_ready` was not pre-existing in the initial `available_outputs` for CU02-R11 and CU02-R17.

## CU02-016

The action `install_text` successfully adds `text_ready` to available_outputs when executed, provided that prerequisites like `runtime_ready` are already present (as confirmed by starting_stock or prior installations). This action consumes one work unit and one remaining call, and it does not conflict with other components unless explicitly required by the target output (e.g., `export_ready`, `layout_ready`). The immediate effect is the addition of `text_ready`, enabling subsequent submissions for deliverables that depend on it (e.g., `text_ready` itself or indirect dependencies). The hypothesis is that `install_text` is a valid, non-conflicting operation when `runtime_ready` is present, and its success is independent of other components unless the target output explicitly requires them.
