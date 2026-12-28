# L1 Skill Library

## CU10-001

The install_export action on work_order_id CU10-R02 failed with candidate_void due to missing export_ready in available_outputs. Pre-call inventory lacked export_ready (required_output), while runtime_ready and other components were present. Resource costs: work_units decreased by 1 (from 9→8), remaining_calls reduced by 1 (10→9). The failure aligns with feedback indicating a missing processing prerequisite. Hypothesis: Without export_ready in available_outputs, install_export cannot proceed, confirming the candidate_void status as a prerequisite check failure.

## CU10-002

Install PDF component failed due to missing prerequisite. Action: install_pdf with work_order_id 'CU10-R04' (and similar cases). Immediate effect: candidate_void status (operation_status: 'candidate_void'), indicating the required output 'pdf_ready' was not present in available_outputs before installation. Pre-call inventory showed 'font_ready', 'glyph_ready', 'runtime_ready' but not 'pdf_ready' for work orders requiring 'pdf_ready' as required_output. This failure aligns with the recorded reason 'missing_processing_prerequisite' in case_outcomes. Testable hypothesis: the absence of 'pdf_ready' in available_outputs (pre-call) directly caused the candidate_void status for install_pdf actions in these work orders.

## CU10-003

The install_preview action on work_order_id 'CU10-R06' failed with candidate_void status, indicating a missing prerequisite (glyph_ready not present in available_outputs: [font_ready, glyph_ready, layout_ready, runtime_ready, text_ready]). Similarly, install_preview on 'CU10-R12' also failed due to missing prerequisite (preview_ready not in available_outputs: [font_ready, glyph_ready, runtime_ready, text_ready]). The immediate effect was operation_status: candidate_void, with work_units reduced by 1 and remaining_calls decremented. Hypothesis: The failure stems from the absence of required prerequisites (glyph_ready for CU10-R06, preview_ready for CU10-R12) despite available_outputs containing other components, as confirmed by case_outcomes and state_diff records.

## CU10-004

Interpret work order failure due to missing prerequisites for Print installation.

## CU10-005

install_screen with work_order_id CU10-R18 failed as candidate_void due to missing_processing_prerequisite. Pre-call available_outputs lacked screen_ready (required_output), though runtime_ready was present. The action's failure confirms that screen_ready must be explicitly available in available_outputs for install_screen to succeed, as both CU10-R18 and CU10-R20 (with text_ready in latter) failed despite runtime_ready in starting_stock. Hypothesis: screen_ready must be in available_outputs for install_screen to avoid candidate_void.

## CU10-006

The action 'install_export' was executed with work_order_id 'CU10-R01', adding 'export_ready' to available_outputs. Pre-call inventory included 7 remaining_calls and 5 work_units; post-action, remaining_calls dropped to 6 and work_units to 4. The installation succeeded (processing_completed), confirming 'export_ready' as a new output. Submission via 'submit_installation' resulted in publication_accepted, validating the required_output 'export_ready' against the target 'Deliver the workstation with Export ready for use.' No prerequisites were missing, as the pre-call state explicitly confirmed 'export_ready' was not present before installation. The hypothesis is that the pre-call absence of 'export_ready' and the presence of 1 release_candidate enabled this success.

## CU10-007

The action 'install_font' was executed across 20 cases, each with a unique work_order_id, adding 'font_ready' to available_outputs and decrementing remaining_calls and work_units by 1. All 20 installations resulted in 'processing_completed' with no voids, confirming 'font_ready' as a new component. The feedback scores (0.2–1.0) indicate successful installations, with 10 cases ending in 'publication_accepted' after submission. Prerequisites were met in all cases, as 'font_ready' was added to available_outputs without prior existence, aligning with starting_stock descriptions of empty or runtime-only images. The immediate effect consistently added 'font_ready' and reduced resources, with no conflicts or failures recorded.

## CU10-008

The action 'install_glyph' was executed across 20 cases, each adding 'glyph_ready' to available_outputs, reducing remaining_calls by 1, and consuming 1 work_unit. All 20 installations resulted in 'processing_completed' status with no failures. The component 'glyph_ready' was added to the image in every case, confirming its availability post-installation. The required_output for each case varied, but the installation of 'glyph_ready' was consistently successful, leading to submission acceptance when all target outputs were ready. The key prerequisite was the presence of 'runtime_ready' in the initial state, which was confirmed in 10 cases. The immediate effect was the addition of 'glyph_ready' to available_outputs, with no removals, and a decrement in remaining_calls and work_units.

## CU10-009

The install_layout action was executed seven times across different work orders (CU10-R06, CU10-R07, CU10-R08, CU10-R11, CU10-R14, CU10-R16, CU10-R17), each time adding "layout_ready" to available_outputs and decrementing remaining_calls and work_units by 1. All installations resulted in "processing_completed" with no failures. Submissions for three cases (CU10-R07, CU10-R11, CU10-R17) were accepted, confirming "layout_ready" met required_output criteria. The pre-call inventory always included "font_ready", "glyph_ready", and "runtime_ready", with "layout_ready" added as the new output. A hypothesis: if "layout_ready" is installed and required_output is satisfied, submission will be accepted.

## CU10-010

Install PDF component on work order CU10-R09, adding pdf_ready to available_outputs, reducing work_units from 6 to 5 and remaining_calls from 8 to 7. The install_pdf action (arguments: work_order_id=CU10-R09) completed processing, producing pdf_ready. Submission of pdf_ready to CU10-R09 was accepted (publication_accepted), with pre-submission available_outputs including font_ready, glyph_ready, raster_ready, runtime_ready, text_ready. The action's success depends on the pre-call inventory of 11 work_units and 1 release_candidate, which were depleted during installation. Hypothesis: The observed processing_completed status for install_pdf in CU10-R09 is validated by the pre-call state of 6 work_units and 8 remaining_calls, with no missing prerequisites beyond the locked PDF component.

## CU10-011

The action 'install_preview' with work_order_id 'CU10-R11' added 'preview_ready' to available_outputs, reducing remaining_calls from 8 to 7 and work_units from 6 to 5. The install succeeded as 'preview_ready' was not pre-existing in available_outputs (pre-call state: ['font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'screen_ready']). The immediate effect confirms 'preview_ready' is now present, with no removed outputs. A hypothesis: if 'preview_ready' is absent in pre-call inventory and 'install_preview' is called with valid work_order_id, the action will add 'preview_ready' and decrement resources as observed.

## CU10-012

install_print with work_order_id CU10-R13 added print_ready to available_outputs, reduced remaining_calls by 1 and work_units by 1. Pre-call inventory: font_ready, glyph_ready, raster_ready, runtime_ready, text_ready. Post-action: print_ready added. Hypothesis: Installation succeeded due to available_release_candidates and required_output matching, with no prerequisite conflicts.

## CU10-013

The action `install_raster` was executed for work orders CU10-R01, CU10-R09, CU10-R13, and CU10-R15. Each call added `raster_ready` to available_outputs, reduced remaining_calls by 1, and consumed 1 work unit. The immediate effect was `processing_completed` with `raster_ready` added. Pre-call inventory included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` (missing `raster_ready`). The required_output varied per work order (export_ready, pdf_ready, print_ready, raster_ready), but `install_raster` succeeded in all cases. Submission for each work order was accepted, but this is separate from the installation’s direct effect. The hypothesis is that `raster_ready` is a prerequisite for work orders targeting `raster_ready` as required_output, though this is unconfirmed without further evidence.

## CU10-014

The install_runtime action was executed across 10 distinct work orders (CU10-R01 to CU10-R19), each with unique targets but shared pre-call states: 13 remaining calls, 11 work units, and empty available_outputs. Each installation added 'runtime_ready' to available_outputs, reduced remaining_calls by 1, and consumed 1 work unit. All 10 installations resulted in processing_completed with no failures, and subsequent submissions (submit_installation) accepted all work orders with publication_accepted. The shared pre-call inventory (13 calls, 11 units) and action binding (install_runtime) predict the observed success, as each installation met its specific required_output through the runtime component, with no missing prerequisites in the evidence.

## CU10-015

The install_screen action adds 'screen_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1 per execution. In four parallel cases (CU10-R08, CU10-R11, CU10-R16, CU10-R17), the action successfully added 'screen_ready' to the image, with two submissions (CU10-R11 and CU10-R17) resulting in publication_accepted. The installation succeeded when 'screen_ready' was not already present in the pre-call inventory, aligning with the required_output for each work_order_id. The immediate effect includes 'screen_ready' in available_outputs, with no removed outputs, and the operation_status remains processing_completed until submission.

## CU10-016

The action 'install_text' was executed for multiple work orders (CU10-R01, CU10-R04, CU10-R06, CU10-R08, CU10-R09, CU10-R12, CU10-R13, CU10-R14, CU10-R15, CU10-R16, CU10-R19, CU10-R20) with 'text_ready' added to available_outputs in all cases. Each installation consumed 1 work unit and reduced remaining_calls by 1. The immediate effect was 'processing_completed' with 'text_ready' added, confirmed by state_diff records. Pre-call inventory for each case lacked 'text_ready' (missing in all 12 cases), and post-installation it was present. The hypothesis is that 'text_ready' installation succeeds when work_order_id is valid and required_output is 'text_ready', as evidenced by 12 successful processing_completed outcomes with no failures.
