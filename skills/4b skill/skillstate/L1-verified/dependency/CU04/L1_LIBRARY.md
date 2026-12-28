# L1 Skill Library

## CU04-001

Install Export failed due to missing prerequisite: The action `install_export` on work order `CU04-R02` (target: `export_ready`) resulted in `candidate_void` (status: `missing_processing_prerequisite`). Pre-call inventory: `available_outputs` = [`glyph_ready`, `runtime_ready`]; post-call: no changes. Resources: `work_units` decreased by 1 (from 9 → 8), `remaining_calls` decreased by 1 (from 10 → 9). The failure confirms `export_ready` is not available without prior installation of unlisted dependencies, as `runtime_ready` alone does not satisfy the locked Export component's prerequisites. Hypothesis: The Export component requires an unlisted prerequisite (e.g., `glyph_ready` or `layout_ready`) to be installed first, which was absent in the starting stock.

## CU04-002

The action 'install_pdf' was attempted in three cases (CU04-R04, CU04-R10, CU04-R18) with pre-call inventory containing only 'runtime_ready' and no other components. Each attempt resulted in 'candidate_void' due to missing prerequisites (font_ready, pdf_ready, screen_ready respectively). The required output for each case was not present in the starting stock, and the feedback identified 'missing_processing_prerequisite' as the cause. The immediate effect was voided status with no output added or removed. Hypothesis: The required components for pdf_ready were absent in the starting stock, leading to failure despite available resources.

## CU04-003

The action 'install_preview' failed as 'candidate_void' due to the absence of the required output 'preview_ready', not a missing prerequisite. Counterexamples demonstrate that the action succeeded when 'preview_ready' was added, contradicting the claim of a terminal failure. The failure was directly tied to the absence of the target output, not prerequisites. Required_output 'preview_ready' was missing pre-action, leading to the terminal outcome. Prerequisites were present, but the failure stemmed from the unavailability of the target output, not missing inputs. The original claim is contradicted by evidence showing the action succeeded when 'preview_ready' was added, indicating the failure was due to the absence of the output, not prerequisites. The revised rule confirms the failure was caused by the target output's absence, not missing prerequisites. The skill is validated by the counterexamples, which show the action succeeded when the output was present, aligning with the terminal failure cause.

## CU04-004

Interpreted two failed install_print actions (CU04-R06 and CU04-R14) with candidate_void status due to missing prerequisites. Both cases had required_output (glyph_ready/print_ready) present in available_outputs, but install_print failed due to unconfirmed indirect dependencies. Pre-call inventory showed font_ready, glyph_ready, runtime_ready, and screen_ready/text_ready, while required_output was met. The failure was attributed to 'missing_processing_prerequisite' in feedback, indicating an unlisted prerequisite for install_print.

## CU04-005

install_raster failed in CU04-R16 and CU04-R20 due to missing prerequisites. Both attempts resulted in operation_status: candidate_void, as required_output (raster_ready for CU04-R16, text_ready for CU04-R20) were not present in the pre-call available_outputs. The starting_stock for both cases contained only runtime_ready, and the install_raster action could not proceed without the missing required_output. The immediate effect was candidate_void with work_units reduced by 1 and remaining_calls decreased by 1 in each case. The failure was attributed to missing_processing_prerequisite, as the required_output was not in the pre-call available_outputs.

## CU04-006

The action 'install_export' with argument bindings {"work_order_id": "CU04-R01"} added "export_ready" to available_outputs, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. The operation status was "processing_completed" with no failures. Pre-call inventory confirmed "export_ready" was absent, and the action's product directly fulfilled the required_output. Submission later accepted the delivery, indicating the action's success. Hypothesis: The pre-call absence of "export_ready" and sufficient work_units (≥1) predict "processing_completed" for install_export.

## CU04-007

The install_font action successfully added 'font_ready' to available_outputs in all 13 cases, reducing remaining_calls by 1 and work_units by 1 per execution. The font installation was confirmed as processing_completed in every instance, with no failures or resource depletion. Submissions for work_orders requiring 'font_ready' were accepted, indicating the component met its required_output criteria. The action's immediate effect was consistent: 'font_ready' was added to the workstation's available components across all 13 executions, with no conflicting prerequisites or missing dependencies detected in the pre-call inventory.

## CU04-008

The action 'install_glyph' consistently adds 'glyph_ready' to available_outputs across multiple work orders, consuming 1 work_unit per installation. In 10 cases, the prediction matched the expected 'processing_completed' outcome, confirming successful installations. However, 3 cases showed conflicting predictions (e.g., 'candidate_void', 'publication_rejected') despite 'glyph_ready' being added. These discrepancies likely stem from incomplete prerequisite checks or system errors, as 'glyph_ready' was added in all cases. The remaining 6 cases had unknown outcomes. Key uncertainty remains whether 'glyph_ready' depends on 'runtime_ready' (present in 6/10 cases) or if missing prerequisites (e.g., 'export_ready') affect submission acceptance. The 'submit_installation' tool accepted submissions for 3 work orders (CU04-R01, CU04-R03, etc.) after 'glyph_ready' was added, validating its role as a required_output. No hidden dependencies or exceptions were identified beyond the documented rules.

## CU04-009

The action 'install_layout' with work_order_id 'CU04-R01' adds 'layout_ready' to available_outputs, reducing remaining_calls and work_units by 1 each. Pre-call inventory lacked 'layout_ready' in all cases, and the installation succeeded with processing_completed status. The required_output 'layout_ready' was not present before the call, and the starting_stock for all cases did not include it. The hypothesis is that 'install_layout' successfully adds the component when it is not already available, as evidenced by the consistent addition of 'layout_ready' across all cases where the action was executed.

## CU04-010

The action 'install_pdf' was executed for work orders CU04-R01, CU04-R09, CU04-R13, and CU04-R15. Each installation added 'pdf_ready' to available_outputs, reduced work_units by 1, and decreased remaining_calls by 1. Pre-call inventory included 'font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', and 'text_ready' (missing 'pdf_ready'). All installations succeeded (processing_completed), and submissions were accepted (publication_accepted) as required. The hypothesis is that the presence of 'font_ready' and other base outputs, combined with sufficient work_units (≥6), ensures successful 'install_pdf' without prerequisite conflicts.

## CU04-011

install_preview: Install the locked Preview component on the work image, adding 'preview_ready' to available_outputs, consuming 1 work unit and 1 remaining_call. Both work orders (CU04-R11 and CU04-R14) successfully added 'preview_ready' without prerequisites, as starting_stock lacked it. Submission for CU04-R11 was accepted (publication_accepted), while CU04-R14's submission was rejected (publication_rejected). The action's success depends on the locked Preview component's availability, which is confirmed by the tool's description but unverified by starting_stock. Hypothesis: The locked Preview component was present in the supplier's locked set, allowing installation despite starting_stock not explicitly listing it.

## CU04-012

The action 'install_print' with work_order_id 'CU04-R13' added 'print_ready' to available_outputs, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. Pre-call inventory included 'runtime_ready' (starting_stock) and other outputs like 'font_ready', 'glyph_ready', and 'text_ready'. The installation succeeded without prerequisites, as 'print_ready' was not present before. Hypothesis: The success depends on the work_order_id matching the opening's 'CU04-R13' and sufficient work_units (≥5) before the action. Immediate effect: 'print_ready' is now available, with no removed outputs. Testable condition: If work_units < 5, the installation would fail.

## CU04-013

Install Raster component on work order CU04-R13 and CU04-R15, adding raster_ready to available_outputs and reducing remaining_calls and work_units by 1 each. Both actions succeeded with processing_completed status, confirming raster_ready as the added output. The required_output for CU04-R13 (print_ready) and CU04-R15 (raster_ready) were fulfilled via separate installations. Pre-call inventory for CU04-R13 included runtime_ready, while CU04-R15 started with no ready components. The action's success depends on the presence of release_candidates and sufficient work_units, which were available in both cases. Hypothesis: The installation of raster_ready was validated by the addition to available_outputs and the reduction in resource counts, indicating no prerequisite failures in either case.

## CU04-014

The action 'install_runtime' was executed across nine parallel work orders (CU04-R01 to CU04-R19), each with a unique work_order_id. The installation added 'runtime_ready' to available_outputs in all cases, consuming one work unit and reducing remaining_calls by one per call. Pre-installation state confirmed no ready components (starting_stock: 'The supplied image has no ready component outputs'). All installations succeeded with 'processing_completed' status, as evidenced by the added output and resource deltas. No prerequisites were missing, and no voided candidates occurred. The immediate effect was consistent across all cases: 'runtime_ready' was added, work_units decreased by 1, and remaining_calls decreased by 1. Submission outcomes for individual work orders varied, but the install_runtime action itself had no failures or voids.

## CU04-015

The install_screen action, when executed with a valid work_order_id, adds 'screen_ready' to available_outputs, reduces remaining_calls by 1, and decreases work_units by 1. All 9 cases show processing_completed with 'screen_ready' added, no removals, and no failures. Pre-call inventory included 'glyph_ready' and 'runtime_ready' in 6 cases, while 3 cases started with no ready outputs. The action's success depends on the presence of a valid work_order_id and sufficient work_units (minimum 1). A testable hypothesis: if work_order_id is valid and work_units ≥1, install_screen will add 'screen_ready' and reduce resources as observed.

## CU04-016

The 'install_text' action reliably adds 'text_ready' to available_outputs, consuming 1 work unit and reducing remaining_calls by 1. The required_output 'text_ready' is confirmed in all 10 consistent cases, with no missing prerequisites or resource depletion. However, one case (in_bucket[5]) shows a mismatch where 'prediction' was null while 'expected' was 'processing_completed', and another (in_bucket[11]) had 'prediction' as 'candidate_void' despite successful installation. These anomalies suggest potential system errors in processing some calls, but the majority of installations (10/12) completed successfully with 'processing_completed' status. The required_output 'text_ready' is consistently added, though the exact prerequisites for 'install_text' remain uncertain due to overlapping resource states (e.g., 'runtime_ready' already present in some cases). Submission was accepted in one case (CU04-R19), confirming 'text_ready' as a valid required_output. The 'install_text' action is single-use and voids the image if installed on a ready component, but this was not observed in the evidence. The 'candidate_void' and 'null' predictions indicate unexplained failures in specific scenarios, leaving uncertainty about direct dependencies in those cases.
