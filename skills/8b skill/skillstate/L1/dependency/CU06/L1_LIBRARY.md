# L1 Skill Library

## CU06-001

The action 'install_export' was executed with work_order_id 'CU06-R02', resulting in a 'candidate_void' operation status. The pre-call available_outputs were ['font_ready', 'glyph_ready', 'runtime_ready'], but the required 'export_ready' component failed due to a missing_processing_prerequisite. The state changes included decrementing remaining_calls by 1, work_units by 1, and marking work_order_ended and candidate_voided as true. The hypothesis is that the absence of 'export_ready' in available_outputs and the failed prerequisite 'missing_processing_prerequisite' directly caused the candidate_void status, as evidenced by the pre-call inventory and feedback.

## CU06-002

install_pdf with work_order_id CU06-R04 failed due to missing prerequisite, resulting in candidate_void status. The action consumed 1 work unit and reduced remaining calls by 1, ending the work order with irreversible failure. Available outputs before the call included font_ready, glyph_ready, runtime_ready, and text_ready, but the installation could not proceed as required.

## CU06-003

The action 'install_preview' on work_order_id 'CU06-R08' resulted in a 'candidate_void' status due to a missing prerequisite. The pre-call inventory lacked 'preview_ready' in available_outputs, preventing successful installation. This failure aligns with the recorded 'missing_processing_prerequisite' reason, confirming the operation's irreversibility. The exact output 'preview_ready' was absent, and no subsequent state changes resolved this gap, maintaining the voided candidate status.

## CU06-004

The action 'install_print' was executed on work_order_id 'CU06-R06' but resulted in 'candidate_void' due to a missing processing prerequisite. The pre-call inventory lacked 'print_ready' in available_outputs, which is required for the installation. This failure propagated to work_order_id 'CU06-R14' and 'CU06-R16' with identical outcomes, reducing work_units and remaining_calls while marking the work_order_ended and candidate_voided flags. The hypothesis is that the absence of 'print_ready' in the starting_stock and unmet dependencies caused the void status, as no prerequisite was fulfilled to proceed with the installation.

## CU06-005

install_raster failed due to missing prerequisite
Action: install_raster
Arguments: {"work_order_id": "CU06-R20"}
Immediate Effect: operation_status: candidate_void
Pre-call available_outputs: ["font_ready", "glyph_ready", "runtime_ready", "text_ready"]
Result: Installation voided (missing_processing_prerequisite) with work_units:7, remaining_calls:9, work_order_ended: true. The raster component was not installed as it required an unmet dependency, leaving text_ready intact but the order terminated.

## CU06-006

install_export executed on work_order_id CU06-R01, adding export_ready to available_outputs. Pre-call inventory included font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, text_ready. Resource costs: remaining_calls decreased by 1 (from 7 to 6), work_units decreased by 1 (from 5 to 4). Processing completed without irreversible failure. Hypothesis: The presence of starting_stock with no ready components and the locked Export component's installation prerequisites were satisfied, enabling successful processing of install_export with 1 work unit and 1 remaining call consumed.

## CU06-007

The action 'install_font' was executed with work_order_id 'CU06-R01', adding 'font_ready' to available_outputs. This succeeded by consuming 1 remaining_call and 1 work_unit, confirmed by state_diff showing 'font_ready' as newly added. The operation_status 'processing_completed' indicates successful installation without irreversible failure, aligning with feedback process_scores. Pre-call inventory ['glyph_ready', 'runtime_ready'] lacked 'font_ready', which was directly produced by the install_font tool, fulfilling the required_output for the Font installation task.

## CU06-008

install_glyph was executed on work_order_id CU06-R01, adding 'glyph_ready' to available_outputs. The action consumed 1 remaining_call and 1 work_unit, resulting in processing_completed status. Pre-call inventory included 'runtime_ready', and no prerequisites were missing. The operation successfully produced the required output without voiding the candidate.

## CU06-009

The action 'install_layout' with argument {"work_order_id": "CU06-009"} executed successfully, adding 'layout_ready' to available_outputs. It consumed 1 work unit and reduced remaining_calls by 1. The operation_status is 'processing_completed', with no removed outputs. Pre-call inventory included 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready', satisfying prerequisites. The process_score was 0.625, indicating successful installation without irreversible failure. This aligns with the observed state_diff and immediate_effect across multiple cases.

## CU06-010

install_pdf with work_order_id CU06-R01/CU06-R09

Action: install_pdf
Arguments: {"work_order_id":"CU06-R01"}
Immediate Effect: processing_completed
Added: ["pdf_ready"]
Removed: []
State Changes: /available_outputs added "pdf_ready", /remaining_calls -1, /work_units -1
Pre-call Inventory: ["font_ready","glyph_ready","layout_ready","runtime_ready","text_ready"]
Resource Cost: 1 work unit

Hypothesis: The installation of PDF (install_pdf) succeeded in adding "pdf_ready" to available_outputs when the pre-call inventory lacked this output, with a process score of 0.75-0.857, confirming processing_completed status without prerequisite failures.

## CU06-011

The action 'install_preview' with work_order_id 'CU06-R11' successfully added 'preview_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. Pre-call inventory included ['font_ready', 'glyph_ready', 'runtime_ready', 'screen_ready'], with no missing prerequisites. The operation status is 'processing_completed' and no irreversible failure occurred.

## CU06-012

Installed Print component, adding 'print_ready' to available_outputs. Consumed 1 work unit and 1 remaining call. Pre-call inventory included font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready. Hypothesis: Presence of prerequisite components and sufficient work units enabled successful installation, leading to processing_completed status.

## CU06-013

Action: install_raster with work_order_id CU06-R08, CU06-R13, CU06-R15. Immediate effect: Added 'raster_ready' to available_outputs (processing_completed). Resource changes: work_units -1, remaining_calls -1. Prerequisites: No prior 'raster_ready' in available_outputs. Post-installation state confirms successful installation without voiding the candidate.

## CU06-014

The action 'install_runtime' was executed with work_order_id 'CU06-R01' (and similarly for other cases), adding 'runtime_ready' to available_outputs. This consumed 1 work unit and 1 remaining call, transitioning the state from an empty available_outputs list to ['runtime_ready']. Submissions for all work orders (e.g., 'CU06-R01', 'CU06-R03', etc.) achieved 'publication_accepted' with full required outputs (e.g., 'export_ready', 'font_ready', etc.) present. The schema 'task_effect_event_v5' records these outcomes, confirming successful processing and delivery of all targeted components.

## CU06-015

The action 'install_screen' was executed with work_order_id 'CU06-R06', adding 'screen_ready' to available_outputs. It consumed 1 remaining_call and 1 work_unit, resulting in processing_completed. Feedback scored 0.5, indicating partial success. The output 'screen_ready' was confirmed in all cases, with no missing prerequisites. Resource deductions and output additions align with the observed state_diff, validating the installation's irreversibility.

## CU06-016

The action 'install_text' successfully added 'text_ready' to available_outputs across multiple work orders (CU06-R01, CU06-R04, CU06-R06, etc.), consuming 1 work unit and 1 remaining call each time. Pre-call inventory consistently included font_ready, glyph_ready, and runtime_ready, with no prior 'text_ready' present. Submissions for these work orders were accepted (publication_accepted), confirming the installation's validity. The hypothesis is that the presence of font_ready, glyph_ready, and runtime_ready, along with valid work unit allocation, predicts successful 'text_ready' installation without prerequisite conflicts.
