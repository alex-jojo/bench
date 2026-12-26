# L1 Skill Library

## CU07-001

The action 'install_export' with work_order_id 'CU07-R02' resulted in a 'candidate_void' status due to a missing prerequisite. Pre-call inventory included 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready', but 'export_ready' was absent. The installation failed because the required output 'export_ready' was not present, leading to irreversible failure. Resource costs: work_units decreased by 1 (from 9 to 8), remaining_calls decreased by 1 (from 10 to 9). The hypothesis is that the absence of 'export_ready' in the pre-call inventory directly caused the candidate_void status, as the tool requires it to proceed.

## CU07-002

Identify and install the correct component based on the required output, ensuring all prerequisites are met before submission.

## CU07-003

install_preview with work_order_id CU07-R06 failed as candidate_void due to missing_processing_prerequisite. The pre-call available_outputs included font_ready, glyph_ready, layout_ready, runtime_ready, and text_ready, but the action failed because the required dependencies for preview installation were not met. The immediate effect shows work_order_ended and candidate_voided status with remaining_calls reduced by 1 and work_units depleted. The hypothesis is that the missing prerequisite relates to an unlisted component dependency, as the available_outputs did not include preview_ready or its required predecessors, leading to irreversible failure.

## CU07-004

The action 'install_print' was executed with work_order_id 'CU07-R14', but failed due to a missing prerequisite. The pre-call inventory lacked 'print_ready' in available_outputs, leading to a 'candidate_void' status. The operation consumed 1 work unit and reduced remaining_calls by 1, but the task remained unfulfilled. The failure is attributable to the absence of the required output, not resource depletion or repeated operations.

## CU07-005

install_screen with work_order_id CU07-R18 failed due to missing prerequisite. The action attempted to install the locked Screen component but failed with operation_status: candidate_void. Pre-call available_outputs included font_ready, glyph_ready, runtime_ready but lacked screen_ready. The state transitioned to work_order_ended: true, candidate_voided: true, work_units: 8, remaining_calls: 9. The immediate_effect records the failure with terminal.outcome.task_success: false and reason: missing_processing_prerequisite. No outputs were added, but the state flags and resource counts were modified. The hypothesis is that the missing prerequisite was screen_ready, which was not present in available_outputs before the call.

## CU07-006

install_export with work_order_id CU07-R01 completed processing, adding export_ready to available_outputs. Consumed 1 work unit and 1 remaining call. Required_output export_ready achieved. Submission_tool submit_installation pending. Pre-call inventory included runtime_ready and other components; no missing prerequisites detected. Hypothesis: Processing success predicted by available_outputs and resource counts before the call.

## CU07-007

The action 'install_font' with work_order_id 'CU07-R01' added 'font_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. This was confirmed in case 'CU07-R01' (step/2), where the operation status was 'processing_completed' and no prerequisites were missing. The pre-call inventory included 'glyph_ready' and 'runtime_ready', and the post-call state included 'font_ready', 'glyph_ready', and 'runtime_ready'.

## CU07-008

{"action": "install_glyph", "arguments": {"work_order_id": "CU07-R01"}, "effect": {"observations": {"kind": "observations", "value": {"operation_status": "processing_completed"}}, "state": {"changes": [{"after": "glyph_ready", "op": "added", "path": "/available_outputs"}, {"op": "delta", "path": "/remaining_calls", "value": -1}, {"op": "delta", "path": "/work_units", "value": -1}], "compared": true, "kind": "state_diff", "missing": []}, "evidence": [{"case": "CU07-R01", "action_id": "step/1", "condition": {"opening": {"initial": {"work_order_id": "CU07-R01", "title": "Export installation", "target": "Deliver the workstation with Export ready for use.", "required_output": "export_ready", "starting_stock": "The supplied image already contains runtime_ready. The supplier has performed no other listed installations.", "resources": {"release_candidates": 1, "base_worksheets": 1, "work_units": 11}, "remaining_calls": 13, "submission_tool": "submit_installation"}}}, "state": {"remaining_calls": 13, "work_units": 11, "available_outputs": ["runtime_ready"]}, "after_state": {"work_order_ended": false, "candidate_voided": false, "work_units": 10, "remaining_calls": 12, "available_outputs": ["glyph_ready", "runtime_ready"]}, "state_diff": [{"path": "/available_outputs", "op": "added", "after": "glyph_ready"}, {"path": "/candidate_voided", "op": "missing_before", "after": false}, {"path": "/remaining_calls", "op": "changed", "before": 13, "after": 12}, {"path": "/work_order_ended", "op": "missing_before", "after": false}, {"path": "/work_units", "op": "changed", "before": 11, "after": 10}], "observations": {"operation": {"status": "processing_completed", "irreversible_failure": false}, "observation.work_order_id": "CU07-R01"}, "feedback": {"process_score": 0.125}, "event": {"name": "install_glyph", "arguments": {"work_order_id": "CU07-R01"}}, "immediate_effect": {"operation_status": "processing_completed", "added": ["glyph_ready"], "removed": []}}]}}

## CU07-009

The action 'install_layout' successfully added 'layout_ready' to available_outputs, consuming 1 work unit and 1 remaining call. Hypothesis: Installing 'layout_ready' was feasible due to pre-call inventory containing 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready', with sufficient work_units (7) and remaining_calls (9) before the operation. The outcome aligns with processing_completed status, confirming the installation's validity without prerequisites conflicts.

## CU07-010

The action 'install_pdf' with work_order_id 'CU07-R01' successfully added 'pdf_ready' to available_outputs, consuming 1 work unit and 1 remaining call. Submission of the work order resulted in 'publication_accepted' for the target 'Deliver the workstation with PDF ready for use.' The pre-call inventory included 'font_ready', 'glyph_ready', 'layout_ready', 'raster_ready', 'runtime_ready', and 'text_ready', with 6 work units available. The operation status was 'processing_completed' with no irreversible failures, and the process score was 0.75. A testable hypothesis is that installing PDF requires the work_order_id and sufficient work units, leading to the addition of 'pdf_ready' when prerequisites are met.

## CU07-011

install_preview with work_order_id CU07-R11 completed processing, adding preview_ready to available_outputs. The action consumed 1 remaining_call and 1 work_unit, transitioning from 7 to 6 calls and 5 to 4 units. The operation_status is processing_completed, confirmed by the irreversible_failure flag remaining false. The pre-call inventory lacked preview_ready, which was successfully installed, while font_ready, glyph_ready, layout_ready, runtime_ready, screen_ready, and text_ready were already present. The hypothesis is that the installation succeeded due to the absence of preview_ready in the initial available_outputs and the presence of required resources (1 release_candidate, 1 base_worksheet, 11 work_units).

## CU07-012

install_print with work_order_id CU07-R13 added print_ready to available_outputs, consumed 1 remaining_call and 1 work_unit. Hypothesis: The pre-call absence of print_ready in available_outputs (state: ['font_ready','glyph_ready','layout_ready','raster_ready','runtime_ready','text_ready']) and valid release_candidate count (1) predicted processing_completed status. The action's product 'print_ready' fulfilled the required_output, while resource costs (work_units:5→4, remaining_calls:7→6) align with single-use installation rules.

## CU07-013

The action 'install_raster' with argument binding {"work_order_id": "CU07-R01"} executed successfully, adding 'raster_ready' to available_outputs. The operation status is 'processing_completed', reducing remaining_calls by 1 and work_units by 1. Pre-call inventory included ['font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'text_ready'], post-call inventory adds 'raster_ready'. No removals occurred. The process_score was 0.625, indicating partial efficiency. This aligns with the shared pre-call state across cases, where 'install_raster' consistently added 'raster_ready' without prerequisite failures. Hypothesis: The installation succeeded due to the presence of required inputs in the pre-call inventory, as evidenced by the added output and resource deductions.

## CU07-014

The action 'install_runtime' with work_order_id 'CU07-R03' added 'runtime_ready' to available_outputs, reducing work_units by 1 and remaining_calls by 1. This aligns with the pattern across cases where Runtime installation completes processing, producing 'runtime_ready' and consuming resources, while other components (font, glyph, etc.) were later submitted independently. The hypothesis is that Runtime installation succeeds when starting from empty available_outputs, 11 work_units, and 13 remaining calls, as observed in all cases.

## CU07-015

install_screen with work_order_id CU07-R08 added screen_ready to available_outputs, consumed 1 work unit and 1 remaining call, processing_completed with no errors. Pre-call inventory included font_ready, glyph_ready, layout_ready, runtime_ready, text_ready. Hypothesis: Installing screen component adds screen_ready when work_order_id CU07-R08 has available_outputs containing font_ready, glyph_ready, layout_ready, runtime_ready, text_ready and work_units ≥1.

## CU07-016

The action 'install_text' was executed with work_order_id 'CU07-R01', adding 'text_ready' to available_outputs. This reduced work_units by 1 and remaining_calls by 1, with processing_status 'processing_completed'. The pre-call inventory included 'font_ready', 'glyph_ready', and 'runtime_ready', confirming no redundant installation. The operation succeeded without prerequisites, aligning with the starting_stock and available_outputs, and contributed to subsequent submissions like 'CU07-R01' publication acceptance.
