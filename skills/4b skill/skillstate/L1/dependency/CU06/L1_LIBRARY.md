# L1 Skill Library

## CU06-001

install_export failed due to missing prerequisite: export_ready not in starting_stock. Pre-call inventory: available_outputs = ["glyph_ready", "runtime_ready"], required_output = "export_ready". Action: install_export (work_order_id: CU06-R02). Immediate effect: operation_status = "candidate_void" (missing_processing_prerequisite). Resources: remaining_calls = 9, work_units = 8. Hypothesis: The supplier-locked export_ready component was not pre-installed in the starting_stock, violating the supplier-locked release rule for required_output.

## CU06-002

The action 'install_pdf' on work_order_id 'CU06-R10' resulted in 'candidate_void' due to missing prerequisites. Pre-call available_outputs included 'glyph_ready' and 'runtime_ready', but 'pdf_ready' was not present. The failure reason was 'missing_processing_prerequisite', indicating required components (e.g., font_ready or glyph_ready) were uninstalled or absent. This voided the candidate status, reduced remaining_calls by 1, and consumed 1 work_unit. The required_output 'pdf_ready' remained uninstalled, with 'runtime_ready' persisting as a shared output. A hypothesis: missing dependencies (e.g., font_ready) preclude pdf_ready installation without prior component readiness.

## CU06-003

The install_preview action on work_order_id CU06-R08 failed with candidate_void due to missing prerequisites. Pre-call inventory showed available_outputs: [font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready], but required_output preview_ready was not met. The failure was attributed to missing_processing_prerequisite, as evidenced by feedback from both CU06-R08 and CU06-R12 cases. This suggests that preview_ready depends on layout_ready or other unconfirmed dependencies, though the exact missing component remains unresolved. The action consumed 1 work_unit and 1 remaining_call, leaving 5 work_units and 7 remaining_calls. The candidate_void status indicates the installation could not proceed due to unmet requirements, though the specific prerequisite is not definitively identified in the evidence.

## CU06-004

install_print failed due to missing prerequisites, resulting in candidate_void status across three cases. The required_output for each work_order_id (CU06-R06, CU06-R14, CU06-R16) was not aligned with the action taken, leading to task failure. The available_outputs included glyph_ready, font_ready, and runtime_ready, but the install_print action required unmet dependencies. Immediate effect: operation_status 'candidate_void', work_units reduced by 1, remaining_calls decreased by 1, and work_order_ended marked as true. Pre-call inventory facts (e.g., required_output, available_outputs) and action bindings (install_print) predict the failure. Hypothesis: missing_processing_prerequisite is due to misalignment between action and required_output, not resource depletion.

## CU06-005

The action `install_raster` was attempted on work order `CU06-005` but failed with `candidate_void` due to a missing prerequisite. Before the call, available_outputs included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` (required_output). The installation of `raster_ready` was voided, reducing `work_units` by 1 and marking the work_order as ended. The failure was attributed to `missing_processing_prerequisite`, though `text_ready` was already present. The immediate effect confirms the voided state, with no new outputs added. A hypothesis remains that the prerequisite for `install_raster` was unmet despite pre-call inventory, though evidence does not clarify the exact missing condition.

## CU06-006

install_export with work_order_id CU06-R01 added export_ready (from no available_outputs), consumed 1 remaining_call and 1 work_unit. Pre-call inventory: font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, text_ready. Post-installation: export_ready, font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, text_ready. Submission accepted publication_accepted for required_output export_ready.

## CU06-007

The 'install_font' action was executed across 20 work orders (CU06-R01 to CU06-R20), adding 'font_ready' to available_outputs in each case. Each installation reduced remaining_calls by 1 and work_units by 1, with 16 successful processing_completed outcomes. Font readiness was confirmed in 19 cases, and submissions for 7 work orders (CU06-R03, CU06-R07, CU06-R09, CU06-R11, CU06-R13, CU06-R15, CU06-R17, CU06-R19) were accepted when all required outputs (font_ready, layout_ready, pdf_ready, etc.) were ready. The operation succeeded without failure, with no repeated installations or resource depletion.

## CU06-008

The install_glyph action reliably adds 'glyph_ready' to available_outputs, consuming one work unit and one remaining call, with no failures across 20 cases. Pre-call states included 'runtime_ready' in 19 cases, while one case started with no ready outputs. The action's success is confirmed by 20 instances of 'processing_completed' and 'glyph_ready' addition, with no conflicting prerequisites or resource depletion. A hypothesis is that the action's effect is consistent when called on work orders with 'glyph_ready' as the required_output, given the 100% success rate in 20 distinct scenarios.

## CU06-009

The 'install_layout' action successfully added 'layout_ready' to available_outputs in all 7 cases, reducing remaining_calls by 1 and work_units by 1 per call. Submissions for work_orders requiring 'layout_ready' were accepted (publication_accepted) when all required outputs were present, confirming the component's readiness as a prerequisite for delivery. The installation's success was validated by the absence of irreversible_failure and the presence of 'layout_ready' in available_outputs across all 7 cases.

## CU06-010

The action 'install_pdf' with work_order_id 'CU06-R09' added 'pdf_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The installation succeeded (processing_completed), and submission for the PDF target was accepted (publication_accepted). Pre-call inventory showed 'font_ready', 'glyph_ready', 'layout_ready', and 'runtime_ready' as available, with no prior 'pdf_ready'. The hypothesis is that installing PDF when it's not already present (as per starting_stock) leads to successful processing and submission, given the absence of prerequisites and sufficient resources.

## CU06-011

The action `install_preview` was executed with work_order_id `CU06-R11`, adding `preview_ready` to available_outputs. This installation consumed 1 work_unit and reduced remaining_calls from 9 to 8. The operation status was `processing_completed`, confirmed by the state_diff showing `preview_ready` added. Subsequent submission via `submit_installation` resulted in `publication_accepted`, with the work_order ending successfully. Pre-call inventory included `font_ready`, `glyph_ready`, `runtime_ready`, and `screen_ready`, but `preview_ready` was absent before installation. No prerequisites were missing, as the required_output `preview_ready` was directly achieved through the install_preview action.

## CU06-012

The action 'install_print' was executed, adding 'print_ready' to available_outputs. Pre-call inventory included ['font_ready', 'glyph_ready', 'layout_ready', 'raster_ready', 'runtime_ready', 'text_ready'], with remaining_calls=7 and work_units=5. The installation succeeded, reducing remaining_calls to 6 and work_units to 4. The required_output 'print_ready' was fulfilled, and submission later accepted the work_order (CU06-R13) with publication_accepted. Hypothesis: The installation succeeded because the required_output was not missing (pre-call inventory lacked 'print_ready'), and resources (work_units=5 ≥ 1) were sufficient for the single-release component.

## CU06-013

The action 'install_raster' was executed three times across different work orders (CU06-R08, CU06-R13, CU06-R15), each time adding 'raster_ready' to available_outputs while decrementing remaining_calls (from 9→8, 8→7, 8→7) and work_units (from 7→6, 6→5, 6→5). All installations resulted in 'processing_completed' with feedback scores 0.8, 0.75, and 0.857. Two submissions (CU06-R13 and CU06-R15) were accepted as 'publication_accepted', confirming 'raster_ready' met the required_output. Pre-call inventory included 'font_ready', 'glyph_ready', 'layout_ready', and 'runtime_ready' in all cases, with no missing prerequisites. The immediate effect was the addition of 'raster_ready' and no removals, validated by state_diff records.

## CU06-014

The action 'install_runtime' was executed with work_order_id 'CU06-R01' (and others), adding 'runtime_ready' to available_outputs. This consumed 1 work_unit and reduced remaining_calls by 1. Pre-call inventory had no ready outputs, and the action succeeded without prerequisites. Immediate effect: 'runtime_ready' added, remaining_calls=12, work_units=10. Submissions for all cases (export_ready, font_ready, etc.) were accepted after runtime_ready was installed, confirming that runtime is a shared prerequisite for multiple required_outputs. Hypothesis: The presence of 'runtime_ready' in available_outputs (post-install) directly enabled submission acceptance for all target work_orders, as no other outputs were missing.

## CU06-015

Install Screen component for work_order_id CU06-R06, adding screen_ready to available_outputs. The required_output is glyph_ready, but the action installs screen_ready. This operation consumes one remaining_call and one work_unit, reducing them from 11 to 10 and 9 to 8 respectively. The submission for this work_order_id (CU06-R06) was accepted with publication_accepted status, confirming screen_ready is now ready. The required_output glyph_ready remains unaddressed in this action, as the task focuses on screen_ready installation.

## CU06-016

The 'install_text' action was executed across 13 distinct work orders (CU06-R01, CU06-R04, CU06-R06, etc.), each adding 'text_ready' to available_outputs while decrementing remaining_calls and work_units by 1 per call. All 13 installations resulted in 'processing_completed' status, with 'text_ready' appearing in 13/13 cases. Submissions for 'text_ready' (CU06-R19) and other required outputs (export_ready, pdf_ready, etc.) were accepted, confirming all requested outputs were present. The observed effect is the addition of 'text_ready' to available_outputs, with no missing prerequisites, leading to publication_accepted outcomes for all submitted work orders.
