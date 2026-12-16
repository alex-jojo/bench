# L1 Skill Library

## CU04-001

install_export requires export_ready as a prerequisite. Failure occurs when export_ready is absent, leading to candidate_void status. Success requires export_ready in available_outputs before installation. The counterexample confirms that adding export_ready allows processing_completion, validating the prerequisite dependency. No other inventory changes or resource limits affect this condition. The prerequisite is necessary but not sufficient, as other components like runtime_ready are already present in starting_stock. Uncertainty remains about alternative dependencies not observed in the provided examples.

## CU04-002

analyze_installation_failure_for_pdf_component_installation_on_work_order_cu04_r04_corrected_counterexamples_detected','counts':{'consistent':2,'contradicted':1,'unknown':0},'in_bucket':[{'state':{'opening':{'initial':{'title':'Font installation','target':'Deliver the workstation with Font ready for use.','required_output':'font_ready','starting_stock':'The supplied image already contains runtime_ready. The supplier has performed no other listed installations.'}}},'action':{'name':'install_pdf','arguments':{'work_order_id':'<current>'}}},'prediction':'candidate_void','expected':'candidate_void'},{'state':{'opening':{'initial':{'title':'PDF installation','target':'Deliver the workstation with PDF ready for use.','required_output':'pdf_ready','starting_stock':'The supplied image already contains runtime_ready. The supplier has performed no other listed installations.'}}},'action':{'name':'install_pdf','arguments':{'work_order_id':'<current>'}}},'prediction':'candidate_void','expected':'candidate_void'},{'state':{'opening':{'initial':{'title':'Screen installation','target':'Deliver the workstation with Screen ready for use.','required_output':'screen_ready','starting_stock':'The supplied image already contains runtime_ready. The supplier has performed no other listed installations.'}}},'action':{'name':'install_pdf','arguments':{'work_order_id':'<current>'}}},'prediction':null,'expected':'candidate_void'}],'cross_counts':{'counterexample':4},'cross_feedback':[{'state':{'opening':{'initial':{'title':'Export installation','target':'Deliver the workstation with Export ready for use.','required_output':'export_ready','starting_stock':'The supplied image has no ready component outputs.'}}},'action':{'name':'install_pdf','arguments':{'work_order_id':'<current>'}}},'operation_status':'processing_completed','added':['pdf_ready'],'verdict':'counterexample','claim':'PDF installation failed due to insufficient resources.','reason':'Operation status shows processing_completed and pdf_ready was added, contradicting failure claim.'},{'state':{'opening':{'initial':{'title':'PDF installation','target':'Deliver the workstation with PDF ready for use.','required_output':'pdf_ready','starting_stock':'The supplied image has no ready component outputs.'}}},'action':{'name':'install_pdf','arguments':{'work_order_id':'<current>'}}},'operation_status':'processing_completed','added':['pdf_ready'],'verdict':'counterexample','claim':'PDF installation failed due to missing prerequisites.','reason':'install_pdf produced pdf_ready in available_outputs, contradicting failure claim.'},{'state':{'opening':{'initial':{'title':'Print installation','target':'Deliver the workstation with Print ready for use.','required_output':'print_ready','starting_stock':'The supplied image already contains runtime_ready.'}}},'action':{'name':'install_pdf','arguments':{'work_order_id':'<current>'}}},'operation_status':'processing_completed','added':['pdf_ready'],'verdict':'counterexample','claim':'installation_failure_for_pdf_component_installation','reason':'install_pdf action completed successfully (processing_completed) with pdf_ready added, contradicting failure claim.'},{'state':{'opening':{'initial':{'title':'Raster installation','target':'Deliver the workstation with Raster ready for use.','required_output':'raster_ready','starting_stock':'The supplied image has no ready component outputs.'}}},'action':{'name':'install_pdf','arguments':{'work_order_id':'<current>'}}},'operation_status':'processing_completed','added':['pdf_ready'],'verdict':'counterexample','claim':'PDF installation failed due to insufficient resources','reason':'install_pdf operation completed successfully, adding pdf_ready. No resource constraints noted in operation_status.'}]},

## CU04-003

install_preview requires screen_ready as a prerequisite. The original failure case lacked screen_ready, leading to candidate_void, while the counterexample included it, enabling processing_completed. The presence of screen_ready is necessary for install_preview success, as evidenced by contrasting inventory states and operation statuses.

## CU04-004

install_print on work_order_id CU04-R06 failed with candidate_void status. The action installed the locked Print component but failed due to missing_processing_prerequisite. Available outputs before the call were ['font_ready', 'glyph_ready', 'runtime_ready', 'screen_ready', 'text_ready'], but required dependencies for Print installation were absent. The operation consumed 1 work unit and 1 remaining call, ending the work order with candidate_voided=true. The required_output 'print_ready' was not produced, and the task_success flag was false.

## CU04-005

The action 'install_raster' was executed on work_order_id 'CU04-R16', resulting in a 'candidate_void' status due to a missing prerequisite. The pre-call inventory lacked 'raster_ready' in available_outputs, despite containing 'runtime_ready'. This triggered an irreversible failure with a process score of 0.571, reducing work_units by 1 and remaining_calls by 1. The work_order_ended and candidate_voided flags were set to true, while available_outputs were fully removed. The failure was explicitly attributed to the absence of 'raster_ready', which was not present in the starting_stock or previously installed components.

## CU04-006

install_export with work_order_id: CU04-R01

Action: install_export
Argument bindings: {"work_order_id": "CU04-R01"}
Immediate effect: operation_status: processing_completed, added: ["export_ready"], removed: [], state_diff: {"/available_outputs": {"op": "added", "after": "export_ready"}, "remaining_calls": {"op": "delta", "value": -1}, "work_units": {"op": "delta", "value": -1}}

Hypothesis: The installation of Export (export_ready) succeeded due to the pre-call inventory lacking "export_ready" and the action's binding to the work_order_id CU04-R01, resulting in processing_completed status with resource costs applied.

## CU04-007

install_font with work_order_id CU04-R01 added font_ready to available_outputs, consuming 1 work unit and 1 remaining call. Pre-call inventory lacked font_ready, triggering installation. Post-installation outputs: [font_ready, glyph_ready, runtime_ready]. Resource costs: work_units 9 → 8, remaining_calls 11 → 10. Hypothesis: Font installation succeeds when font_ready is absent, adding it while decrementing work_units and remaining_calls by 1.

## CU04-008

The action 'install_glyph' with argument {"work_order_id": "CU04-R01"} successfully processed, adding 'glyph_ready' to available_outputs. This resulted in a state change where 'glyph_ready' was added, remaining_calls decreased by 1, and work_units decreased by 1, confirming 'processing_completed' status without prerequisites or resource depletion.

## CU04-009

The action 'install_layout' requires the presence of 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready' in available_outputs, along with sufficient work_units and remaining_calls, to produce 'layout_ready' and transition to 'processing_completed'. These four components are necessary prerequisites, as all successful cases (6/6) included them. Work_units and remaining_calls are consumed during installation. The presence of additional components like 'screen_ready' does not affect success. Two cases with null predictions remain uncertain, but no counterexamples exist to contradict the rule.

## CU04-010

install_pdf with work_order_id CU04-R01, CU04-R09, CU04-R13, CU04-R15

Immediate effect: processing_completed added 'pdf_ready' to available_outputs, reduced work_units by 1 and remaining_calls by 1

Hypothesis: The installation of the PDF component succeeds when pre-call inventory contains ['font_ready','glyph_ready','layout_ready','runtime_ready','text_ready'] and work_units ≥ 6, but this is neither sufficient nor necessary to guarantee success. The 'processing_completed' status confirms success when prerequisites are met, while 'candidate_void' status shows failures with identical inputs, indicating unresolved direct dependencies. Testable pre-call condition: inventory must contain ['font_ready','glyph_ready','layout_ready','runtime_ready','text_ready'] and work_units ≥ 6. However, this condition is necessary but not sufficient, as counterexamples show failures with identical inputs. The exact prerequisites remain uncertain due to conflicting outcomes across examples.

## CU04-011

install_preview with work_order_id CU04-R11

Action: install_preview
Arguments: {"work_order_id": "CU04-R11"}
Immediate Effect: {"operation_status": "processing_completed", "added": ["preview_ready"], "removed": []}

Pre-call Inventory: available_outputs = ["glyph_ready", "runtime_ready", "screen_ready"]
Post-call Inventory: available_outputs = ["glyph_ready", "preview_ready", "runtime_ready", "screen_ready"]
Resource Changes: work_units = 8 → 7, remaining_calls = 10 → 9

Hypothesis: The installation of preview_ready succeeded due to sufficient work units and remaining calls, with no required prerequisites specified in the tool's documentation. The counterexample invalidates claims about unlisted prerequisites, confirming the tool operates independently of other components' presence.

Counts: {"consistent": 2, "contradicted": 0, "unknown": 0}

Cross-Feedback: The counterexample demonstrates the hypothesis's flaw by showing the tool's documentation lacks prerequisite specifications, making claims about dependencies untestable. The installation's success depends solely on resource availability and the component's locked status, not on other outputs' presence.

## CU04-012

The action 'install_print' successfully installed the Print component, adding 'print_ready' to available_outputs. This consumed 1 remaining call and 1 work unit, reducing them to 6 and 4 respectively. The operation status was 'processing_completed' with no prerequisites missing, confirming the installation's validity. The work_order_ended remains false, pending submission.

## CU04-013

install_raster with work_order_id CU04-R13 requires font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, and text_ready as prerequisites, along with sufficient work_units (≥1) to succeed. The presence of these six outputs and ≥1 work_unit predicts processing_completed, as evidenced by two successful installations. However, cross_feedback contradicts this by showing cases where these prerequisites were incomplete (e.g., missing pdf_ready) leading to candidate_void. The hypothesis is that all six outputs are necessary, but uncertainty remains about whether additional dependencies or inventory changes could affect outcomes, as only one group of examples was observed. The revised rule holds for the observed cases but cannot rule out unobserved factors.

## CU04-014

install_runtime executed on work_order_id CU04-R01, adding runtime_ready to available_outputs while consuming 1 work unit and 1 call. The action succeeded with processing_completed status, confirming runtime component installation without prerequisites or failures. Pre-call inventory showed empty available_outputs, 11 work_units, and 13 remaining_calls.

## CU04-015

The action 'install_screen' with work_order_id 'CU04-R02' added 'screen_ready' to available_outputs, reduced remaining_calls by 1, and decreased work_units by 1. The operation_status was 'processing_completed' with no irreversible failures, confirming the installation of the Screen component without prerequisites conflicts.

## CU04-016

The action 'install_text' successfully added 'text_ready' to available_outputs across multiple work orders (CU04-R01, CU04-R04, CU04-R06, etc.), consuming 1 work unit and reducing remaining calls by 1. All submissions for 'text_ready' were accepted ('publication_accepted'), confirming the Text component met its required output. The installation did not require prior components, as 'text_ready' was added directly to the image without dependencies, aligning with the 'starting_stock' of no pre-existing Text output. This outcome validates the Text installation as a standalone, supplier-locked release.
