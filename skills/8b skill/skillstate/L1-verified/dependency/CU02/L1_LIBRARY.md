# L1 Skill Library

## CU02-001

analyze_installation_failure_for_export_component

## CU02-002

install_pdf failed due to missing layout_ready prerequisite. Pre-call available_outputs lacked layout_ready, causing candidate_void. Cross-feedback shows layout_ready's presence enabled success, proving it's a required prerequisite. Testable condition: layout_ready must be in available_outputs before install_pdf. Uncertainty remains about other unobserved prerequisites.

Counts: 2 consistent, 0 contradicted, 0 unknown. In-bucket: 2 failed installs with missing layout_ready. Cross-feedback: 1 counterexample (layout_ready present succeeded), 1 no_counterexample (layout_ready absent failed). Resource limits and work unit availability were not factors in the failure.

{"counts":{"consistent":2,"contradicted":0,"unknown":0},"in_bucket":[{"state":{"opening":{"initial":{"title":"Font installation","target":"Deliver the workstation with Font ready for use.","required_output":"font_ready","starting_stock":"The supplied image already contains runtime_ready. The supplier has performed no other listed installations.","resources":{"release_candidates":1,"base_worksheets":1,"work_units":11},"remaining_calls":13,"submission_tool":"submit_installation","work_order_id":"<current>"}},"state":{"work_order_ended":false,"candidate_voided":false,"work_units":8,"remaining_calls":10,"available_outputs":["font_ready","glyph_ready","runtime_ready","text_ready"]}},"action":{"name":"install_pdf","arguments":{"work_order_id":"<current>"}}},"prediction":"candidate_void","expected":"candidate_void"},{"state":{"opening":{"initial":{"title":"PDF installation","target":"Deliver the workstation with PDF ready for use.","required_output":"pdf_ready","starting_stock":"The supplied image already contains runtime_ready. The supplier has performed no other listed installations.","resources":{"release_candidates":1,"base_worksheets":1,"work_units":11},"remaining_calls":13,"submission_tool":"submit_installation","work_order_id":"<current>"}},"state":{"work_order_ended":false,"candidate_voided":false,"work_units":9,"remaining_calls":10,"available_outputs":["glyph_ready","raster_ready","runtime_ready"]}},"action":{"name":"install_pdf","arguments":{"work_order_id":"<current>"}}},"prediction":"candidate_void","expected":"candidate_void"}],"cross_counts":{"counterexample":1,"no_counterexample":1,"uncertain":0},"cross_feedback":[{"state":{"opening":{"initial":{"title":"Export installation","target":"Deliver the workstation with Export ready for use.","required_output":"export_ready","starting_stock":"The supplied image has no ready component outputs. The supplier has performed no other listed installations.","resources":{"release_candidates":1,"base_worksheets":1,"work_units":11},"remaining_calls":13,"submission_tool":"submit_installation","work_order_id":"<current>"}},"state":{"work_order_ended":false,"candidate_voided":false,"work_units":6,"remaining_calls":8,"available_outputs":["font_ready","glyph_ready","layout_ready","runtime_ready","text_ready"]}},"action":{"name":"install_pdf","arguments":{"work_order_id":"<current>"}},"operation_status":"processing_completed","added":["pdf_ready"],"removed":[],"verdict":"counterexample","claim":"layout_ready must be present in available_outputs before install_pdf to avoid candidate_void status.","reason":"install_pdf failed due to missing layout_ready; cross-example shows layout_ready present led to success, proving it's a required prerequisite."}]}

## CU02-003

install_preview with work_order_id CU02-003 failed due to missing_processing_prerequisite, resulting in candidate_void status. The action consumed 1 work unit and 1 remaining call, ending the work order. Available outputs before the call included font_ready, glyph_ready, raster_ready, runtime_ready, and text_ready, but preview_ready was not present. The operation's failure was recorded with a process_score of 0.5 and irreversible_failure set to true.

## CU02-004

The action 'install_print' requires 'raster_ready' as a prerequisite. The original hypothesis that its absence caused 'candidate_void' was contradicted by a counterexample where 'raster_ready' was present and installation succeeded. This confirms 'raster_ready' is necessary but not sufficient on its own. The revised rule states 'raster_ready' must be available for 'install_print' to complete, as its absence directly leads to failure while its presence allows success. Uncertainty remains about other potential dependencies not observed in the examples. The condition is testable: check 'raster_ready' in available_outputs before 'install_print' to avoid 'candidate_void'.

## CU02-005

install_screen with work_order_id CU02-005 failed due to missing_processing_prerequisite. The action attempted to install the locked Screen component but failed because 'screen_ready' was not present in available_outputs. Pre-call inventory showed ['glyph_ready', 'raster_ready', 'runtime_ready'] for CU02-R18 and ['font_ready', 'glyph_ready', 'runtime_ready', 'text_ready'] for CU02-R20, neither containing 'screen_ready'. The operation status became 'candidate_void' with irreversible_failure: true, reducing work_units by 1 and remaining_calls by 1. No outputs were added; 'screen_ready' remained uninstalled. The hypothesis is that 'screen_ready' was a required_prerequisite absent from the starting_stock and available_outputs, causing the installation to void the work order.

## CU02-006

The action 'install_export' with argument binding 'work_order_id': 'CU02-R01' executed successfully, adding 'export_ready' to available_outputs. This action consumed 1 work unit and 1 remaining call, transitioning the state from {"available_outputs":["font_ready","glyph_ready","layout_ready","pdf_ready","runtime_ready","text_ready"],"work_units":5,"remaining_calls":7} to {"available_outputs":["export_ready","font_ready","glyph_ready","layout_ready","pdf_ready","runtime_ready","text_ready"],"work_units":4,"remaining_calls":6}. The operation_status is 'processing_completed', confirming the Export component installation without prerequisites or failures. Hypothesis: The pre-call absence of 'export_ready' and the presence of other components (font_ready, glyph_ready, etc.) directly enabled the successful installation of 'export_ready' via 'install_export', aligning with the required_output 'export_ready' and resource constraints.

## CU02-007

The action 'install_font' with work_order_id 'CU02-R01' successfully added 'font_ready' to available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. This aligns with consistent processing outcomes across cases, where font installation completed without failure, incrementing available_outputs and decrementing resources as expected.

## CU02-008

The action 'install_glyph' with work_order_id 'CU02-R01' successfully added 'glyph_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. Pre-call inventory confirmed 'glyph_ready' was absent, ensuring no irreversible failure. The operation status is processing_completed, with no conflicting prerequisites. Resource costs reflect one call and one work unit consumed, aligning with the tool's single-use constraint. The outcome preserves the image state until submission, adhering to the requirement that missing inventory remains unknown unless fully established.

## CU02-009

install_layout was executed on work_order_id CU02-009, adding 'layout_ready' to available_outputs. This action consumed 1 remaining_call and 1 work_unit, reducing them from 13 to 12 and 11 to 10 respectively. The operation_status is processing_completed with a process_score of 0.625. Pre-call available_outputs were ['font_ready','glyph_ready','runtime_ready','text_ready'], now including 'layout_ready' as the fifth component. No outputs were removed or replaced. The action succeeded without irreversible failure, maintaining the work_order_ended status as false.

## CU02-010

The action 'install_pdf' with argument 'work_order_id'="CU02-R01" successfully added 'pdf_ready' to available_outputs, consuming 1 work unit and 1 remaining call. This outcome was confirmed in both cases (CU02-R01 and CU02-R09) where pre-call inventory included 'font_ready','glyph_ready','layout_ready','runtime_ready','text_ready' and sufficient work_units (6→5). The operation_status 'processing_completed' was recorded, enabling subsequent submission with 'publication_accepted' for both work orders. Hypothesis: Installation succeeded due to pre-call availability of required dependencies and adequate resources.

## CU02-011

install_preview with work_order_id: CU02-R11

Action: install_preview
Arguments: {"work_order_id": "CU02-R11"}
Immediate Effect: {"operation_status": "processing_completed", "added": ["preview_ready"], "removed": []}

Pre-call Inventory: available_outputs = ["font_ready", "glyph_ready", "layout_ready", "runtime_ready", "screen_ready", "text_ready"], work_units = 5, remaining_calls = 7
Post-call Inventory: available_outputs = ["font_ready", "glyph_ready", "layout_ready", "preview_ready", "runtime_ready", "screen_ready", "text_ready"], work_units = 4, remaining_calls = 6

Hypothesis: The installation of preview_ready succeeded due to the presence of prerequisite outputs in available_outputs and sufficient work_units (5 ≥ 1). The processing_completed status confirms the operation's validity without irreversible failure, aligning with the 0.875 process score. The delta of -1 in work_units and remaining_calls reflects the single-use cost of the installation action.

## CU02-012

install_print with work_order_id CU02-R13

Action: install_print
Arguments: {"work_order_id":"CU02-R13"}
Immediate Effect: processing_completed
Added: ["print_ready"]
Removed: []
State Changes: /available_outputs added "print_ready", /remaining_calls -1, /work_units -1
Feedback: process_score 0.8
Pre-call Inventory: glyph_ready, raster_ready, runtime_ready
Post-call Inventory: glyph_ready, print_ready, raster_ready, runtime_ready
Submission Status: publication_accepted
Hypothesis: The installation of print_ready succeeded due to available work_units (8→7) and remaining_calls (10→9), with no missing prerequisites in the pre-call inventory of CU02-R13.

## CU02-013

The action 'install_raster' with work_order_id 'CU02-R02' successfully added 'raster_ready' to available_outputs, reducing work_units and remaining_calls by 1 each. Pre-call inventory included 'glyph_ready' and 'runtime_ready', with no prior 'raster_ready'. The operation status was 'processing_completed', confirmed by state_diff and feedback scores. This aligns with the hypothesis that installing 'raster' completes processing when 'glyph_ready' and 'runtime_ready' are present, as observed in multiple cases (CU02-R02, CU02-R10, CU02-R13, etc.).

## CU02-014

The action 'install_runtime' with argument {"work_order_id":"CU02-014"} successfully added 'runtime_ready' to available_outputs, reducing work_units by 1 and remaining_calls by 1. This installation completed processing without prerequisites, as the pre-call inventory showed no existing outputs. The operation_status is 'processing_completed', and no failures occurred. The exact output added is 'runtime_ready', with no removed outputs. Resource costs were 1 work unit and 1 call.

## CU02-015

The action 'install_screen' with work_order_id 'CU02-R11' successfully added 'screen_ready' to available_outputs, reducing work_units by 1 and remaining_calls by 1. Processing completed with a process_score of 0.75, confirming the installation of the locked Screen component without prerequisites or failures. The pre-call inventory included 'font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', and 'text_ready', which were already present, validating the installation's independence from prior steps. Hypothesis: The installation succeeded due to the absence of conflicting outputs and sufficient work units, aligning with the observed processing_completed status and added output.

## CU02-016

The action 'install_text' was executed across multiple work orders (CU02-R01, CU02-R04, CU02-R06, etc.), adding 'text_ready' to available_outputs. Each call consumed 1 work unit and reduced remaining_calls by 1, with no irreversible failures. The hypothesis is that 'install_text' succeeds when 'text_ready' is not already present, as evidenced by consistent 'processing_completed' status and the addition of 'text_ready' in all cases. Pre-call inventory included 'font_ready', 'glyph_ready', and 'runtime_ready', with 'text_ready' absent before installation.
