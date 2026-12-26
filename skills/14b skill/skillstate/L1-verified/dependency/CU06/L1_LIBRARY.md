# L1 Skill Library

## CU06-001

The action `install_export` was attempted with work_order_id `CU06-R02`, but it resulted in `candidate_void` due to a missing processing prerequisite. Pre-call inventory included `font_ready`, `glyph_ready`, and `runtime_ready`, but no direct prerequisite for `export_ready` was present. The operation consumed 1 work unit and 1 remaining call, ending the work order. Hypothesis: The absence of a required dependency (e.g., `layout_ready` or `raster_ready`) in the available_outputs caused the installation to fail, as `export_ready` likely depends on unmet prerequisites not listed in the starting_stock.

## CU06-002

The action `install_pdf` with argument `work_order_id` was attempted in three cases (CU06-R04, CU06-R10, CU06-R18), each targeting different required outputs (font_ready, pdf_ready, screen_ready). The immediate effect was `operation_status: candidate_void`, with `work_order_ended` set to true, `remaining_calls` reduced by 1, and `work_units` reduced by 1. The prerequisite for `install_pdf` (likely a dependency like `runtime_ready` or another component) was absent in the pre-call `available_outputs` (e.g., missing `pdf_ready` in CU06-R10). The failure reason was `missing_processing_prerequisite`, as the required output was not present, and the action could not proceed. Resource costs were incurred (1 work unit, 1 remaining call), but no outputs were added or removed. The hypothesis: `install_pdf` requires a prerequisite not in `available_outputs`, causing `candidate_void` and ending the work order.

## CU06-003

The `install_preview` action was attempted in two cases (CU06-R08 and CU06-R12), both resulting in `candidate_void` due to a **missing_processing_prerequisite**. Before the call, `available_outputs` included `runtime_ready` but not `preview_ready` (required_output). The operation failed because `preview_ready` was absent, and no prior installation of dependencies (e.g., `layout_ready`) was confirmed. Immediate effects: `candidate_voided` was set to `true`, `work_order_ended` became `true`, and `work_units` decreased by 1. The action’s failure was not due to resource depletion but a missing inventory item (`preview_ready`). Hypothesis: The prerequisite `layout_ready` (or another unmet dependency) was absent, preventing `preview_ready` from being generated, thus voiding the work order.

## CU06-004

The install_print action was attempted in three cases (CU06-R06, CU06-R14, CU06-R16) where the required_output was glyph_ready, print_ready, or raster_ready, respectively. In all cases, the operation failed with a 'missing_processing_prerequisite' status, causing the work order to end in 'candidate_void'. The available_outputs before the call included runtime_ready, font_ready, glyph_ready, screen_ready, text_ready, and sometimes layout_ready, but print_ready was absent. The failure suggests that installing Print required a prerequisite not present in the initial state (e.g., layout_ready or another unlisted dependency). The immediate effect was the voiding of the work image, with no outputs added, and a reduction in remaining_calls and work_units. The observed outcome aligns with the rule that installing a component with missing prerequisites permanently voids the image.

## CU06-005

The action `install_raster` failed due to an unobserved prerequisite not explicitly listed in available_outputs, despite `text_ready` being present. Cross-feedback reveals contradictions: in similar cases, `install_raster` succeeded with `text_ready` and other components, indicating the prerequisite is either unspecified or context-dependent. The failure highlights that dependencies beyond listed outputs may exist, but without explicit identification, their presence remains unconfirmed. The revised rule must account for unlisted prerequisites, though their exact nature remains uncertain.

## CU06-006

The action `install_export` was executed with work_order_id `CU06-R01`, adding `export_ready` to available_outputs. This succeeded because the initial state included required prerequisites (no prior `export_ready`), and resources (work_units=5, remaining_calls=7). The operation consumed 1 work unit and 1 remaining call, leaving work_units=4 and remaining_calls=6. Subsequent submission via `submit_installation` accepted the deliverable `export_ready`, ending the work order. The hypothesis: `install_export` succeeds when `export_ready` is absent in available_outputs, resources permit (work_units ≥1, remaining_calls ≥1), and no prior irreversible failures exist. No missing prerequisites were confirmed; the action’s success relied on initial inventory and valid tool usage.

## CU06-007

The action `install_font` was executed across multiple cases, consistently adding `font_ready` to available_outputs while decrementing `remaining_calls` and `work_units` by 1. Prerequisites included an active work_order (work_order_ended: false) and sufficient resources (work_units ≥ 1). The operation succeeded (`processing_completed`) in all cases, regardless of whether `runtime_ready` was pre-existing. Submissions were accepted when `font_ready` matched the required_output, confirming the installation met delivery goals. Resource depletion and call limits were tracked, but no irreversible failures occurred.

## CU06-008

The action 'install_glyph' successfully added 'glyph_ready' to available outputs, consuming one remaining_call and one work_unit. No prerequisites were required as the operation completed without failure across all cases. The immediate effect was the addition of 'glyph_ready' and decrement of resources, with no prior dependencies inferred from the evidence.

## CU06-009

The action `install_layout` successfully adds `layout_ready` to available_outputs when executed, regardless of the presence of other components like `runtime_ready`, as long as the initial setup allows it. This is evidenced by consistent processing completion across cases (CU06-R01, CU06-R07, etc.), where `layout_ready` was added without failure, even when starting_stock lacked other outputs. The immediate effect includes decrementing remaining_calls and work_units by 1, and no prerequisites beyond the initial image state are required. A testable hypothesis is that `install_layout` succeeds if the work order's required_output is `layout_ready` and the image is not voided, irrespective of other available_outputs.

## CU06-010

The `install_pdf` action was executed, requiring the absence of `pdf_ready` and sufficient work_units (6 remaining) and remaining_calls (8). It added `pdf_ready` to available_outputs, decrementing work_units by 1 (to 5) and remaining_calls by 1 (to 7). The operation succeeded (`processing_completed`) without voiding the candidate. Subsequent submissions accepted the output, confirming `pdf_ready` met the required_output for work orders CU06-R01 (target: `export_ready`, but `pdf_ready` was a side effect) and CU06-R09 (target: `pdf_ready`). The hypothesis: installing a component succeeds when prerequisites (non-conflicting available_outputs, work_units ≥1) are met, and the action's product (`pdf_ready`) is added to inventory without voiding the candidate.

## CU06-011

The success of `install_preview` depends on pre-call presence of required non-conflicting outputs (font, glyph, runtime, screen) and sufficient resources. However, counterexamples show that even with these outputs, installation may fail (`candidate_void`), indicating additional unobserved prerequisites or resource constraints. The original case had all four outputs and succeeded, while counterexamples lacked screen_ready or faced other conflicts, refuting sufficiency of stated conditions. Uncertainty remains about hidden dependencies or resource limits not accounted for in the initial hypothesis.

## CU06-012

The action `install_print` successfully added `print_ready` when prerequisites like `font_ready` and `glyph_ready` were present, aligning with the required_output `print_ready` and enabling `publication_accepted`. However, counterexamples show that `install_print` may fail (`candidate_void`) if required_output mismatches (e.g., `glyph_ready` or `raster_ready` instead of `print_ready`), even with prerequisites. Prerequisites are necessary but not sufficient; submission depends on exact required_output matches. Uncertainty remains about whether missing prerequisites or resource limits caused voids in cases where prerequisites were present but outcomes differed. Direct dependencies are unclear when outcomes conflict or explanations are tied.

## CU06-013

The `install_raster` action succeeds only when both `raster_ready` is absent and prerequisites like `runtime_ready` and `layout_ready` are present. The counterexample (Text installation) shows that while `runtime_ready` was present, `layout_ready` was missing, causing the operation to fail (`candidate_void`). This clarifies that `layout_ready` is a necessary prerequisite. The hypothesis is updated: When `raster_ready` is absent and both `runtime_ready` and `layout_ready` are present, `install_raster` adds `raster_ready` to `available_outputs`, consuming 1 `work_unit` and 1 `remaining_call`. The discrepancy in `work_units` (decreased by 3 in the counterexample) suggests unaccounted resource usage, but the core condition remains tied to prerequisite presence.

## CU06-014

The action `install_runtime` was executed across all cases, adding `runtime_ready` to available_outputs while decrementing `remaining_calls` and `work_units` by 1 each. This installation was a prerequisite for subsequent submissions, as evidenced by the consistent addition of `runtime_ready` before any required_output (e.g., `export_ready`, `font_ready`, etc.) was achieved. The immediate effect of `install_runtime` was successful processing (`processing_completed`) in all cases, with no inventory conflicts or failures recorded. The hypothesis is that installing `Runtime` is a universal prerequisite for completing work orders requiring other components, as it enables subsequent installations and submissions without voiding the image.

## CU06-015

The action `install_screen` with argument `work_order_id` was executed across multiple cases, adding `screen_ready` to `available_outputs` and decrementing `remaining_calls` and `work_units` by 1. Immediate effects included `screen_ready` being added without removals. Resource costs were consistent: 1 call and 1 work unit consumed. Submissions in cases CU06-R11 and CU06-R17 achieved `publication_accepted` after `screen_ready` was present. The hypothesis is that `install_screen` succeeds when `runtime_ready` is present in `available_outputs` (observed in all cases) and `work_units` ≥ 1, though `runtime_ready`'s role as a prerequisite remains unconfirmed due to inconsistent `starting_stock` reports (e.g., CU06-R11 claimed no ready outputs but had `runtime_ready` in state).

## CU06-016

The action `install_text` was executed across multiple work orders, consistently adding `text_ready` to available outputs while decrementing `remaining_calls` and `work_units` by 1. Prerequisites included the absence of `text_ready` in the pre-call inventory (evident from its addition in all cases). The immediate effect was `processing_completed` with no failures, as `text_ready` was the required output in cases like CU06-R19 and CU06-R20. Submissions succeeded when `text_ready` matched the `required_output`, confirming its validity. Other components like `runtime_ready` or `font_ready` in starting_stock did not interfere, as `install_text` is independent. Resource costs were uniform, and no prior installations of `text_ready` were present, avoiding irreversible voids.
