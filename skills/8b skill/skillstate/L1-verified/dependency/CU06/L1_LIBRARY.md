# L1 Skill Library

## CU06-001

The action 'install_export' resulted in 'candidate_void' due to a missing_processing_prerequisite, which was absent in the pre-call inventory. The counterexample shows that when the prerequisite was present, 'export_ready' was successfully added, leading to 'processing_completed'. This confirms the prerequisite is necessary for successful installation. The original failure was caused by the missing prerequisite, not the absence of 'export_ready' itself. The hypothesis remains valid as the prerequisite's presence directly determines the outcome, with no conflicting evidence. Uncertainty persists about other potential dependencies not observed in the examples.

## CU06-002

install_pdf failed due to missing prerequisite layout_ready, resulting in candidate_void status. The action consumed 1 work unit, reducing remaining calls by 1. Available outputs before the call lacked layout_ready, which was present in the counterexample where installation succeeded. The failure was caused by an absent prerequisite, not insufficient resources or work units. The exact status name is candidate_void, with no counterexamples contradicting this condition. The revised rule holds with 3 consistent cases and 1 counterexample, confirming layout_ready as a necessary prerequisite for install_pdf success. No other conditions or exceptions are supported by the evidence. The cross_feedback counterexample directly refutes the original skill's claim by showing layout_ready was available when install_pdf succeeded, proving the failure was due to its absence in the original case. The rule remains valid as it identifies the necessary dependency without assuming additional factors.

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

The action 'install_font' successfully installs the Font component, producing 'font_ready' and consuming 1 work_unit and 1 remaining_call. It succeeds when 'font_ready' is not already present in available_outputs, with no prerequisites beyond the locked component. The operation_status 'processing_completed' confirms success, while 'candidate_void' in one case may indicate an unobserved edge condition. No counterexamples exist, leaving uncertainty about scenarios where 'font_ready' is pre-existing or resource limits intervene.

## CU06-008

install_glyph was executed when runtime_ready was present in available_outputs, producing glyph_ready and consuming 1 work_unit and 1 remaining_call, resulting in processing_completed status. Pre-call inventory included runtime_ready, and no prerequisites were missing. The operation succeeded without voiding the candidate. Uncertainty remains about cases where prediction was null but expected outcome was processing_completed, and whether runtime_ready's presence is strictly necessary or merely coincidental. Cross-validation shows no contradictions, but two unknown cases persist, leaving direct dependencies partially unobserved. The action reliably adds glyph_ready when runtime_ready exists, but prerequisites beyond that are unspecified. No inventory changes except for the added output, and work_order_ended remained false post-operation. The revised rule holds for consistent cases but leaves edge scenarios untested. The skill is valid for scenarios where runtime_ready is available and no other prerequisites are missing, but further examples are needed to resolve uncertainties.

## CU06-009

The action 'install_layout' succeeds when 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready' are present in available_outputs, with 'work_order_id' set to '<current>'. It produces 'layout_ready' without removing outputs, consumes 1 work unit, and reduces remaining_calls by 1. The operation_status becomes 'processing_completed' if prerequisites are met. The seventh case shows an inconsistency where 'candidate_void' prediction conflicts with 'processing_completed' expectation, but no counterexamples exist to challenge the rule. Uncertainty remains about why the seventh case deviated without violating resource limits or inventory constraints.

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

The action 'install_preview' succeeds only if 'screen_ready' is present in pre-call inventory. Its success depends on 'screen_ready' being available, as evidenced by the successful case with 'screen_ready' and failed cases lacking it. The presence of 'screen_ready' is necessary but not sufficient, as other factors may influence outcome. The action produces 'preview_ready' when prerequisites are met, otherwise triggers 'candidate_void' with no output change. Work units and calls decrease on success, remain unchanged on failure. No other dependencies are confirmed by the data.

## CU06-012

Installed Print component, adding 'print_ready' to available_outputs. Consumed 1 work unit and 1 remaining call. Pre-call inventory included font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready. Hypothesis: Presence of prerequisite components and sufficient work units enabled successful installation, leading to processing_completed status.

## CU06-013

Action: install_raster with work_order_id CU06-R08, CU06-R13, CU06-R15. Immediate effect: Added 'raster_ready' to available_outputs (processing_completed). Resource changes: work_units -1, remaining_calls -1. Prerequisites: No prior 'raster_ready' in available_outputs. Post-installation state confirms successful installation without voiding the candidate.

## CU06-014

The action 'install_runtime' adds 'runtime_ready' to available_outputs, consuming 1 work unit. Submissions succeed if all required outputs (e.g., 'export_ready', 'font_ready') are present. Predictions of 'publication_rejected' are contradicted by observed 'processing_completed' outcomes. The installation is necessary but not sufficient for submission; required_output completion is critical. Uncertainty remains about exact dependencies beyond installed components and work unit consumption.

## CU06-015

The action 'install_screen' was executed with work_order_id 'CU06-R06', adding 'screen_ready' to available_outputs. It consumed 1 remaining_call and 1 work_unit, resulting in processing_completed. Feedback scored 0.5, indicating partial success. The output 'screen_ready' was confirmed in all cases, with no missing prerequisites. Resource deductions and output additions align with the observed state_diff, validating the installation's irreversibility.

## CU06-016

The action 'install_text' successfully added 'text_ready' to available_outputs across multiple work orders (CU06-R01, CU06-R04, CU06-R06, etc.), consuming 1 work unit and 1 remaining call each time. Pre-call inventory consistently included font_ready, glyph_ready, and runtime_ready, with no prior 'text_ready' present. Submissions for these work orders were accepted (publication_accepted), confirming the installation's validity. The hypothesis is that the presence of font_ready, glyph_ready, and runtime_ready, along with valid work unit allocation, predicts successful 'text_ready' installation without prerequisite conflicts.
