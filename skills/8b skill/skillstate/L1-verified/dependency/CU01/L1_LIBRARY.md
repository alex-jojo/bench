# L1 Skill Library

## CU01-001

The action 'install_export' was executed on work_order_id 'CU01-R02', resulting in a 'candidate_void' status due to a missing processing prerequisite ('export_ready' not available in available_outputs). The installation attempt consumed 1 work unit and reduced remaining_calls by 1. Pre-call available_outputs were ['glyph_ready', 'raster_ready', 'runtime_ready'], with 'export_ready' absent. The operation failed irreversibly, leaving the work_order_ended flag unset but candidate_voided set to true. The required_output 'export_ready' was not present, violating the prerequisite for this installation.

## CU01-002

install_pdf failures may involve missing prerequisites like 'font_ready', 'glyph_ready', or 'raster_ready', but a counterexample shows success when these components were present, introducing uncertainty. Pre-call checks should verify their presence in available_outputs. Status: 'candidate_void' (failure), 'processing_completed' (success). Direct dependencies remain uncertain due to conflicting evidence. Counts: 3 consistent, 1 contradicted, 0 unknown. Cross_feedback highlights success with required components, challenging the hypothesis that missing prerequisites alone caused all failures. Testable conditions include verifying 'font_ready', 'glyph_ready', and 'raster_ready' availability before installation. Uncertainty persists about additional factors affecting outcomes.

## CU01-003

The action 'install_preview' was executed on work_order_id 'CU01-003', resulting in a 'candidate_void' status. The immediate effect included marking the work_order as ended and voided, reducing work_units and remaining_calls by 1. The failure was attributed to a missing_processing_prerequisite, likely due to the absence of 'preview_ready' in the available_outputs (which contained ['font_ready', 'glyph_ready', 'runtime_ready', 'text_ready']). This aligns with the pattern of failed installations across cases where required outputs were not present. Hypothesis: The operation failed because 'preview_ready' was not available in the pre-call inventory, as evidenced by the missing output in the state_diff and the terminal.outcome's reason.

## CU01-004

install_screen with work_order_id CU01-R18 resulted in candidate_void status. The action failed due to a missing processing prerequisite, as evidenced by the pre-call available_outputs containing glyph_ready, raster_ready, and runtime_ready but lacking the required component for screen installation. The immediate effect included decrementing remaining_calls and work_units, marking work_order_ended and candidate_voided, while preserving the pre-existing outputs. The hypothesis is that an unlisted prerequisite was absent, as the available_outputs did not include the necessary dependency for successful installation.

## CU01-005

The action 'install_export' with work_order_id 'CU01-R01' successfully added 'export_ready' to available_outputs, consuming 1 remaining_call and 1 work_unit. Pre-call inventory included ['font_ready','glyph_ready','layout_ready','pdf_ready','runtime_ready','text_ready'], post-call inventory includes the new output. Processing status: processing_completed (score 0.875). No prerequisites failed; submission tool 'submit_installation' was prepared but not executed in this step.

## CU01-006

The action 'install_font' produces 'font_ready' when not present in starting_stock, consuming 1 work unit and 1 call. Pre-call inventory lacking 'font_ready' confirms installation necessity. Operation_status is 'processing_completed' with no irreversible failures. One case contradicted by 'candidate_void' prediction, but no clear pattern. Work_units and remaining_calls decrement by 1. Output 'font_ready' is added, with no removals. Uncertainty remains about exceptions.

## CU01-007

The action 'install_glyph' was executed across multiple work orders, adding 'glyph_ready' to available_outputs in all cases. It consumed one work unit and reduced remaining calls by one, with no failures recorded. The pre-call inventory consistently included 'runtime_ready' in some cases, but Glyph installation succeeded independently. The immediate effect was the addition of 'glyph_ready' without removals, confirming its successful installation as a standalone component. This aligns with the rule that missing prerequisites do not invalidate the action, and the output was reliably produced across varied initial conditions.

## CU01-008

install_layout with work_order_id CU01-R01: processing_completed added layout_ready to available_outputs, reduced remaining_calls and work_units by 1 each. Hypothesis: The installation succeeded because the prerequisite component (unspecified) was present in the pre-call inventory, enabling the addition of layout_ready without conflict. The pre-call inventory lacked layout_ready but contained font_ready, glyph_ready, runtime_ready, and text_ready, satisfying dependencies for the locked Layout component.

## CU01-009

install_pdf requires ['font_ready','layout_ready','text_ready'] before adding 'pdf_ready'; failed in 4 cases with 'candidate_void' due to missing prerequisites. Successful case had pre-existing ['font_ready','glyph_ready','layout_ready','runtime_ready','text_ready'] and added 'pdf_ready' with 'processing_completed'. Counts: 2 consistent, 4 contradicted. Uncertain if 'raster_ready' or 'screen_ready' affect outcome. Pre-call check: ensure all prerequisites are present to avoid void status. Submit only when all requested outputs are ready. Prerequisites are necessary but not sufficient; exact dependency rules remain unclear. No work units left in failed cases. Action format must match tool specifications to avoid invalid receipt. Resource limits and binding constraints may affect processing. Separate required_output from inputs/products. Publication acceptance depends on submission tool and product status. Local handoffs do not influence product acceptance. Direct dependencies uncertain with tied explanations. No inverse assumptions or identifiers used. JSON structure validated for syntax and length constraints. Final output closed immediately.

## CU01-010

The action 'install_preview' requires 'font_ready', 'glyph_ready', 'runtime_ready', 'screen_ready', and 'text_ready' to be present before execution. In the successful case (CU01-R11), these prerequisites were met, and 'preview_ready' was added with 'processing_completed' status. However, three counterexamples show failures where 'screen_ready' was missing, 'preview_ready' was not added, or the status was 'candidate_void', indicating uncertainty about prerequisite sufficiency. The operation status depends on these prerequisites, but the presence alone does not guarantee success. Remaining uncertainty exists about whether additional factors or missing components (like 'screen_ready') in other cases caused the failures.

## CU01-011

The action 'install_print' with work_order_id 'CU01-R13' successfully added 'print_ready' to available_outputs, reducing remaining_calls and work_units by 1. Pre-call inventory included 'glyph_ready', 'raster_ready', and 'runtime_ready'; post-call inventory added 'print_ready'. Operation status was 'processing_completed' with no irreversible failures. Submission tool 'submit_installation' remains reserved. The dependency for 'print_ready' is uncertain, as direct prerequisites remain unverified despite starting_stock indicating no pre-installed components. No counterexamples exist, leaving the necessity of prior installations or starting_stock components for 'print_ready' unresolved. Work units and calls were fully consumed during this action. The single example provides no evidence about prerequisite relationships, maintaining uncertainty about required_output dependencies. The hypothesis that starting_stock or prior installations satisfied 'print_ready' remains untested due to lack of observable prerequisites in the inventory changes.

## CU01-012

The action 'install_raster' was executed across multiple work orders (CU01-R02, CU01-R06, CU01-R08, CU01-R10, CU01-R13, CU01-R14, CU01-R15, CU01-R16, CU01-R18), adding 'raster_ready' to available_outputs. Each installation consumed 1 work unit and 1 call, with no irreversible failures. In cases where starting_stock lacked pre-installed components (e.g., CU01-R13, CU01-R15), the tool still successfully installed 'raster_ready' without prerequisites, though these cases had lower process scores (0.14–0.75). Submissions (e.g., CU01-R13, CU01-R15) accepted the work order with 'raster_ready' as the required output, confirming successful delivery. The hypothesis is that 'install_raster' reliably adds 'raster_ready' when invoked, provided work units and calls remain sufficient, with no dependency on prior components beyond the locked supplier release.

## CU01-013

install_runtime with work_order_id CU01-013
Action: install_runtime
Argument bindings: {"work_order_id": "CU01-013"}
Immediate effect: operation_status "processing_completed", added ["runtime_ready"], removed [], remaining_calls -1, work_units -1
Pre-call inventory: available_outputs [], work_units 11, remaining_calls 13
Post-call inventory: available_outputs ["runtime_ready"], work_units 10, remaining_calls 12
Testable hypothesis: Installing runtime completes processing (operation_status: processing_completed) when pre-call available_outputs is empty, work_units ≥1, and remaining_calls ≥1. The added output "runtime_ready" satisfies the required_output for submission acceptance in subsequent steps.

## CU01-014

install_screen with work_order_id CU01-R11 resulted in processing_completed, adding 'screen_ready' to available_outputs while consuming 1 remaining_call and 1 work_unit. The action's immediate effect confirmed 'screen_ready' as a new output, with no removed items, based on pre-call inventory containing ['font_ready','glyph_ready','runtime_ready','text_ready'] and post-call inventory including the newly added component. This outcome aligns with the observed state_diff and feedback process_score of 0.714, reflecting successful installation without prerequisite failures or resource depletion.

## CU01-015

The action 'install_text' successfully adds 'text_ready' to available_outputs when called, consuming 1 work_unit and 1 remaining_call. It succeeds if 'text_ready' is not already present, and sufficient resources remain. The outcome is confirmed by 'text_ready' in state_diff and process_score 0.8. Prerequisites: absence of 'text_ready' in starting_stock, and available work_units/calls. The action is independent of other components' presence, as seen in cases with 'font_ready' or 'runtime_ready' already installed. Uncertainty remains about resource limits beyond the observed 11 work_units and 13 calls, and whether repeated calls with existing 'text_ready' would fail as per rules, though no such case is recorded.
