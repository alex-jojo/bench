# L1 Skill Library

## CU07-001

Install Export failed due to missing prerequisite: required_output 'export_ready' not present in pre-call inventory. Both cases (CU07-R02 and CU07-R08) resulted in 'candidate_void' with irreversible_failure: true, as the required output was absent. Work_units decreased by 1 (from 9→8 and 6→5), remaining_calls reduced by 1 (10→9 and 8→7), and candidate_voided was marked true. Available_outputs remained unchanged (font_ready, glyph_ready, runtime_ready, text_ready). The failure was attributed to missing_processing_prerequisite, not resource depletion or repeated operations. Hypothesis: 'export_ready' must be explicitly present in starting_stock for install_export to succeed, as it was not in either case.

## CU07-002

The install_pdf action failed in three cases (CU07-R04, CU07-R10, CU07-R16) with candidate_void status due to missing prerequisites. Before each call, available_outputs included runtime_ready but lacked the required output (font_ready, pdf_ready, raster_ready respectively). The failure was confirmed by terminal.outcome.reason: 'missing_processing_prerequisite'. Pre-call inventory facts: all cases had runtime_ready in available_outputs, but the specific required_output was absent. The action's immediate effect was candidate_void, with work_units reduced by 1 and remaining_calls decreased by 1 in each case. The hypothesis is that the required_output was not present in available_outputs before the install_pdf call, leading to the void status.

## CU07-003

The action 'install_preview' with work_order_id 'CU07-R06' failed as a 'candidate_void' due to a mismatch between the required_output ('glyph_ready') and the installed component ('preview_ready'). Pre-call inventory showed 'font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'text_ready' available, but 'preview_ready' was not required. The action's product ('preview_ready') did not align with the task's target ('Deliver the workstation with Glyph ready for use'), leading to a missing prerequisite error. This failure occurred despite the component being supplier-locked, as the required_output was not the intended installation. The hypothesis is that the action's product must directly match the required_output to avoid voiding the candidate status.

## CU07-004

The action 'install_print' with work_order_id 'CU07-R14' failed as 'candidate_void' due to missing prerequisites. Pre-call available_outputs included 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready', but 'print_ready' was absent. The failure status 'missing_processing_prerequisite' indicates 'print_ready' was not installed, despite sufficient resources (release_candidates=1, work_units=7). The action's immediate effect voided the candidate, ending the work_order_ended and reducing work_units to 6. Hypothesis: 'print_ready' was not in starting_stock or its prerequisite dependencies were unmet, preventing successful installation.

## CU07-005

The action 'install_screen' with work_order_id 'CU07-005' failed as a 'candidate_void' due to a missing prerequisite. Pre-call available_outputs included 'font_ready', 'glyph_ready', and 'runtime_ready', but 'screen_ready' was not present. The installation attempt consumed 1 work_unit and 1 remaining_call, but the required 'screen_ready' output was unattainable, likely due to the locked nature of the Screen component or unmet dependencies. The failure aligns with the case_outcomes indicating 'missing_processing_prerequisite' for 'CU07-R18', where 'screen_ready' was not in the starting_stock or available_outputs. Hypothesis: The absence of 'screen_ready' in pre-call inventory (only 'runtime_ready' in starting_stock) directly caused the candidate_void status, as the Screen component's installation requires unlocked prerequisites not present.

## CU07-006

The action 'install_export' with work_order_id 'CU07-R01' added 'export_ready' to available_outputs, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. Pre-call inventory included 'runtime_ready' (starting_stock) and 1 release_candidate. The operation status was 'processing_completed', confirming successful installation of the Export component without prerequisites missing. The required_output 'export_ready' was fulfilled, and subsequent submission (CU07-R01) was accepted, though this is separate from the immediate effect of the install.

## CU07-007

Install the Font component on the workstation, adding 'font_ready' to available outputs, decrementing work_units and remaining_calls by 1 per call, with all 20 install_font actions resulting in 'processing_completed' and subsequent 'publication_accepted' submissions when required_output was met.

## CU07-008

The action 'install_glyph' was executed for work_order_ids CU07-R01 to CU07-R20, adding 'glyph_ready' to available_outputs in each case. Each installation reduced remaining_calls by 1 and work_units by 1, with no failures. Submissions for work_orders requiring 'glyph_ready' (e.g., CU07-R01, CU07-R03, CU07-R05, etc.) were accepted, confirming 'glyph_ready' was present before submission. The immediate effect was the addition of 'glyph_ready' across all cases, with no prior absence of required resources. A testable hypothesis: the presence of 'runtime_ready' in starting_stock allowed 'glyph_ready' installation without prerequisite gaps, as all cases had 'runtime_ready' pre-existing.

## CU07-009

install_layout was successfully executed across multiple work orders, adding 'layout_ready' to available_outputs, reducing work_units by 1 and remaining_calls by 1 per invocation. The action succeeded in all 11 cases with 'processing_completed' status, confirming 'layout_ready' as a new output in the image. Pre-call inventory included 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready' in all cases, with no missing prerequisites. The hypothesis is that the installation succeeded due to available resources and correct preconditions, as evidenced by the consistent 'processing_completed' outcomes and no irreversible failures.

## CU07-010

Install PDF component to add 'pdf_ready' output when 'release_candidates' > 0 and 'required_output' is not already present in 'available_outputs'. Install only if 'release_candidates' > 0 and 'required_output' is unmet. Decrement work units and remaining calls on installation. Submit for publication acceptance when 'pdf_ready' is added and 'required_output' is met. However, installation may fail (candidate_void) if other unaccounted factors exist, even when conditions appear met. This skill is validated by 1 consistent case, contradicted by 1 case (font_ready already present), and uncertain in 1 case (raster_ready missing but voided). The skill assumes direct dependency on 'release_candidates' and 'required_output' but cannot explain voids in counterexamples, leaving unobserved cases open.

## CU07-011

The action 'install_preview' with work_order_id 'CU07-R11' added 'preview_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The installation succeeded (processing_completed), and submission (submit_installation) confirmed 'preview_ready' as accepted (publication_accepted), ending the work_order. Pre-call inventory included font_ready, glyph_ready, layout_ready, runtime_ready, screen_ready, text_ready; post-installation, preview_ready was added. The required_output 'preview_ready' was fully met, with no missing prerequisites or resource depletion. Hypothesis: The pre-call inventory's presence of 'font_ready', 'glyph_ready', and 'layout_ready' supports the installation's success, though indirect dependencies remain unresolved.

## CU07-012

The action 'install_print' with work_order_id 'CU07-R13' added 'print_ready' to available_outputs, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. Pre-call inventory lacked 'print_ready', confirmed by the state_diff showing it was added. The operation status was 'processing_completed', with no irreversible failure. The required_output 'print_ready' was successfully achieved, and submission later resulted in 'publication_accepted'.

## CU07-013

The action 'install_raster' added 'raster_ready' to available_outputs, reducing remaining_calls by 1 (from 9 to 8) and work_units by 1 (from 7 to 6). This installation succeeded in three cases, confirming the component's availability despite starting_stock indicating no pre-existing outputs. The fourth case showed a null prediction but still added 'raster_ready', suggesting the action's success is independent of explicit prerequisites. The rule aligns with required_output 'raster_ready' for its work_order_id, with no conflicts. One unknown remains: why the fourth case had a null prediction despite successful installation. Resource limits and work order binding were not violated. Required_output 'raster_ready' was achieved without missing prerequisites in three cases, but the fourth case's uncertainty highlights unobserved variables. Direct dependencies remain unclear in this scenario.

## CU07-014

Install runtime component, adding 'runtime_ready' to available outputs, reducing remaining calls and work units by 1 each, with submissions accepted when all required outputs are present. The action 'install_runtime' with work_order_id 'CU07-R03' through 'CU07-R19' successfully added 'runtime_ready' (pre-call: available_outputs=[], remaining_calls=13, work_units=11), resulting in 'runtime_ready' being present in available_outputs after installation. The hypothesis: installing runtime when required_output is not yet present and resources (release_candidates=1, work_units=11) are available leads to processing_completed and submission_accepted when all required outputs are fulfilled.

## CU07-015

The action 'install_screen' was executed four times across distinct work orders (CU07-R08, CU07-R11, CU07-R16, CU07-R17), each time adding 'screen_ready' to available_outputs. Each installation consumed one work unit and reduced remaining_calls by 1, with no removed outputs. The immediate effect was 'processing_completed' for all, confirming screen_ready was successfully added. Submissions for two work orders (CU07-R11, CU07-R17) were accepted, while others remained incomplete. The pre-call inventory included 'runtime_ready' in some cases, but screen_ready was added independently. The action succeeded without prerequisites, as no prior outputs were required for installation. A hypothesis: screen_ready is a standalone component that can be installed independently of other outputs, as evidenced by its addition in four separate work orders with varying starting stocks.

## CU07-016

The action 'install_text' was executed across multiple work orders (CU07-R01, CU07-R02, CU07-R04, CU07-R06, CU07-R07, CU07-R08, CU07-R09, CU07-R11, CU07-R12, CU07-R13, CU07-R14, CU07-R15, CU07-R16, CU07-R17, CU07-R19, CU07-R20), each adding 'text_ready' to available_outputs. Each call consumed 1 work_unit and reduced remaining_calls by 1. All installations resulted in 'processing_completed' with no failures. The required_output 'text_ready' was confirmed in 16 cases, and submissions for work orders requiring it (CU07-R19) were accepted. The immediate effect was the addition of 'text_ready' to available_outputs across all cases, with no overlapping prerequisites or conflicts.
