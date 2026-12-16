# L1 Skill Library

## CU12-001

The action 'install_export' was executed on work_order_id 'CU12-R02', resulting in a 'candidate_void' status due to a missing processing prerequisite. The pre-call inventory included ['font_ready', 'glyph_ready', 'runtime_ready'], but 'export_ready' was not present. The operation consumed 1 work unit and reduced remaining_calls by 1, ending the work order with 'work_order_ended' and 'candidate_voided' set to true. The failure reason explicitly states 'missing_processing_prerequisite', indicating an unmet dependency for the Export component installation.

## CU12-002

The action 'install_pdf' was executed with work_order_id 'CU12-R04' and 'CU12-R10', resulting in a 'candidate_void' status due to a missing processing prerequisite. The immediate effect included removing 'pdf_ready' from available_outputs and marking the work_order as ended. Pre-call inventory for 'CU12-R04' had ['font_ready','glyph_ready','runtime_ready','text_ready'], while 'CU12-R10' had ['font_ready','glyph_ready','runtime_ready']. The feedback indicated a failure with 'missing_processing_prerequisite', suggesting an unmet dependency. A testable hypothesis is that 'pdf_ready' or another required component was absent, as neither case had it in available_outputs before the failed installation.

## CU12-003

install_preview with work_order_id CU12-R08 failed due to missing_processing_prerequisite. The action attempted to install Preview but the required output 'preview_ready' was not present in available_outputs ['font_ready','glyph_ready','layout_ready','raster_ready','runtime_ready','text_ready']. The operation_status became 'candidate_void' after consuming 1 work_unit and 1 remaining_call, leaving work_order_ended=true and candidate_voided=true. The prerequisite 'preview_ready' was missing from the pre-call inventory, leading to irreversible_failure=true in the terminal.outcome.

## CU12-004

The action 'install_print' on work_order_id 'CU12-R06' failed with 'candidate_void' status due to a missing prerequisite. Pre-call inventory included ['font_ready','glyph_ready','layout_ready','runtime_ready','text_ready'], but 'print_ready' was absent. The operation consumed 1 work unit and reduced remaining calls by 1, ending the work order with irreversible failure. The failure was recorded as 'missing_processing_prerequisite', indicating the required component for print installation was not available in the supplied image.

## CU12-005

install_screen with work_order_id CU12-005 failed due to missing_processing_prerequisite. The pre-call available_outputs were ['font_ready', 'glyph_ready', 'runtime_ready'] (CU12-R18) and ['font_ready', 'glyph_ready', 'runtime_ready', 'text_ready'] (CU12-R20), both lacking 'screen_ready'. The operation resulted in candidate_void status, consuming 1 work_unit and reducing remaining_calls by 1. The work_order_ended flag was set to true, and the required_output 'screen_ready' remained unfulfilled. Hypothesis: The absence of 'screen_ready' in available_outputs directly caused the voided operation, as installation requires this output to be present before execution.

## CU12-006

The action 'install_export' was executed with work_order_id 'CU12-R01', adding 'export_ready' to available_outputs. This completed processing with a 1-unit resource cost (work_units: 6→5, remaining_calls: 8→7). Pre-call inventory included ['font_ready','glyph_ready','layout_ready','pdf_ready','runtime_ready'], confirming no prior 'export_ready' output. The operation succeeded without irreversible failure, aligning with the starting_stock's 'no ready components' state and the tool's locked component installation rule. Hypothesis: The action succeeded due to pre-call availability of required resources and absence of conflicting outputs, as evidenced by the state_diff and feedback process_score of 0.857.

## CU12-007

The action 'install_font' with work_order_id 'CU12-007' successfully installed the Font component, adding 'font_ready' to available_outputs. This consumed 1 work unit and 1 remaining call, consistent with the tool's documented effect of producing 'font_ready' upon installation. The operation status was 'processing_completed' with no irreversible failures, confirming the prerequisite absence of 'font_ready' in the pre-call inventory and its addition post-installation.

## CU12-008

install_glyph on work_order_id CU12-008 added glyph_ready to available_outputs, consumed 1 work_unit and 1 remaining_call. Pre-call inventory: [runtime_ready]. Post-call inventory: [glyph_ready, runtime_ready]. Operation status: processing_completed. No prerequisites failed. Resource delta: work_units -1, remaining_calls -1.

## CU12-009

The action 'install_layout' successfully added 'layout_ready' to available_outputs, consuming 1 work unit and 1 call, enabling submission which achieved 'publication_accepted' for work_order_id CU12-R01, CU12-R07, and CU12-R09. This demonstrates precise component installation and submission workflow mastery under shared resource constraints.

## CU12-010

The action 'install_pdf' with work_order_id 'CU12-R01' successfully installed the PDF component, adding 'pdf_ready' to available_outputs. This consumed 1 remaining_call and 1 work_unit, transitioning the state from ['font_ready','glyph_ready','layout_ready','runtime_ready'] to ['font_ready','glyph_ready','layout_ready','pdf_ready','runtime_ready']. The operation_status was 'processing_completed', and the submission_tool 'submit_installation' later achieved 'publication_accepted' for the target 'Deliver the workstation with PDF ready for use.'

## CU12-011

The action 'install_preview' with work_order_id 'CU12-R11' successfully added 'preview_ready' to available_outputs, consuming 1 work unit and 1 remaining call. Pre-call inventory included ['font_ready','glyph_ready','raster_ready','runtime_ready','screen_ready','text_ready'], and the operation status was 'processing_completed' with a process_score of 0.875. The submission later achieved 'publication_accepted' for the required_output 'preview_ready'.

## CU12-012

install_print with work_order_id CU12-R13 added print_ready to available_outputs, consumed 1 work_unit and 1 remaining_call. Hypothesis: The pre-call inventory of font_ready, glyph_ready, raster_ready, runtime_ready, text_ready plus the installation of print_ready met the required_output criteria, enabling publication acceptance via submit_installation. Evidence shows processing_completed with 0.857 process_score before submission, which achieved publication_accepted with 1.0 terminal.outcome.

## CU12-013

The action 'install_raster' was executed across multiple work orders (CU12-R08, CU12-R11, CU12-R13, CU12-R15, CU12-R16, CU12-R17), adding 'raster_ready' to available_outputs. Each installation consumed 1 work unit and reduced remaining calls by 1, with processing status 'processing_completed'. Submissions for work orders requiring 'raster_ready' (CU12-R15) and others (CU12-R11, CU12-R13, CU12-R17) achieved 'publication_accepted' after installation. Pre-call inventory included 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready' (with 'layout_ready' absent in some cases), enabling successful Raster installation without conflicts. Hypothesis: 'install_raster' succeeded due to pre-existing dependencies in available_outputs and sufficient work units, confirming 'raster_ready' as a valid output for submission.

## CU12-014

The action 'install_runtime' was executed with work_order_id 'CU12-014', adding 'runtime_ready' to available_outputs. This consumed 1 remaining_call and 1 work_unit, transitioning the state from empty available_outputs to ['runtime_ready']. The operation_status is 'processing_completed' with no failures, confirming the locked Runtime component installation as per the tool's specification.

## CU12-015

The action 'install_screen' was executed for work orders CU12-R11 and CU12-R17, adding 'screen_ready' to available_outputs. It consumed 1 work unit and 1 remaining call, reducing work_units from 6 to 5 and remaining_calls from 8 to 7. Both submissions were accepted ('publication_accepted') with full resource retention. The operation_status was 'processing_completed' for both cases, with no removed outputs. The pre-call inventory included ['font_ready','glyph_ready','raster_ready','runtime_ready','text_ready'], and the post-call inventory added 'screen_ready'.

## CU12-016

The action 'install_text' with work_order_id 'CU12-R19' added 'text_ready' to available_outputs, reducing work_units by 1 and remaining_calls by 1. The operation status was 'processing_completed', indicating successful installation without prerequisites or resource depletion. This aligns with the pre-call inventory containing 'font_ready', 'glyph_ready', and 'runtime_ready', and the post-installation state confirming 'text_ready' as a new output. The hypothesis is that the installation succeeded due to the presence of required inputs and sufficient work_units, as evidenced by the delta changes and confirmed output addition.
