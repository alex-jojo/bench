# L1 Skill Library

## CU08-001

The action 'install_export' with work_order_id 'CU08-R02' failed as 'candidate_void' due to missing prerequisites. Pre-call inventory for CU08-R02 had 'glyph_ready' and 'runtime_ready' (starting_stock), but 'export_ready' was absent, violating the required_output. Both cases (CU08-R02 and CU08-R08) failed with 'candidate_void' because the required 'export_ready' was not in the initial available_outputs. The immediate effect was 'candidate_voided' status, reduced work_units (from 10→8), and 'work_order_ended' set to true. Hypothesis: Missing 'export_ready' in starting_stock directly causes 'candidate_void' for 'install_export', as evidenced by both cases sharing the same prerequisite absence.

## CU08-002

The install_pdf action failed in three cases (CU08-R04, CU08-R10, CU08-R16) due to missing_processing_prerequisite, where the required_output 'pdf_ready' was not present in available_outputs before the call. The system voided the candidate_void status because the prerequisite for installing PDF (pdf_ready) was absent, even though the action was intended to produce it. The immediate effect was candidate_void, with no outputs added or removed, as the installation could not proceed without the required output already available.

## CU08-003

The action 'install_preview' with work_order_id 'CU08-003' failed as 'candidate_void' due to a missing prerequisite. Pre-call inventory included 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready', but 'preview_ready' could not be achieved. The work order ended, work units decreased by 1, and remaining calls dropped by 1. The failure reason was 'missing_processing_prerequisite', indicating an unmet dependency for 'preview_ready' not present in the available_outputs. Hypothesis: 'preview_ready' requires an unlisted component not in starting_stock or available_outputs.

## CU08-004

The action 'install_print' on work_order_id 'CU08-R06' failed with 'candidate_void' due to missing prerequisite 'print_ready', as the required output was not present in the pre-call available_outputs ['font_ready', 'glyph_ready', 'runtime_ready', 'screen_ready', 'text_ready']. The operation consumed 1 work_unit and 1 remaining_call, leaving 6 work_units and 8 remaining_calls. The failure aligns with the feedback 'missing_processing_prerequisite', confirming that 'print_ready' was not pre-installed or available for installation. The hypothesis is that the missing prerequisite is 'print_ready', which is not present in the starting_stock or available_outputs, leading to the voided candidate status.

## CU08-005

The action 'install_raster' was attempted on work_order_id 'CU08-R20', but failed with status 'candidate_void' due to a missing prerequisite. Before the call, available_outputs included 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready'. The installation voided the candidate status, reduced remaining_calls by 1, and consumed 1 work_unit. The failure reason 'missing_processing_prerequisite' indicates an unmet dependency, though 'text_ready' was present in available_outputs. The required_output 'text_ready' remains uninstalled, and no outputs were added or removed. The hypothesis is that 'text_ready' was incorrectly assumed available, but its absence is critical for 'raster_ready' installation.

## CU08-006

The action 'install_screen' with work_order_id 'CU08-R18' failed as 'candidate_void' due to a missing prerequisite. Pre-call available_outputs included ['font_ready', 'glyph_ready', 'runtime_ready'], but the installation voided the only image, reducing work_units by 1 and remaining_calls by 1. The required_output 'screen_ready' was not achieved, with feedback citing 'missing_processing_prerequisite'. The hypothesis is that an unlisted dependency or missing component (e.g., a prerequisite not in starting_stock) caused the failure, as 'runtime_ready' alone was insufficient for 'screen_ready' installation.

## CU08-007

Install Export component, adding 'export_ready' to available_outputs with a processing_completed status. The action consumed 1 work unit and 1 remaining call, transitioning from 5 work units to 4 and 7 calls to 6. The pre-call inventory included 'runtime_ready' and 7 available outputs, with 'export_ready' absent before installation. The operation succeeded without prerequisites missing, as the locked Export component was installed per the supplier-locked release rule. The immediate effect confirms 'export_ready' is now available, with no removed outputs or voided candidates. The submission later accepted the target 'export_ready' as publication_accepted, validating the installation's correctness.

## CU08-008

The 'install_font' action successfully adds 'font_ready' to available_outputs, consuming 1 work unit and 1 remaining_call. All 19 cases confirm 'font_ready' is added, with no failures, and the operation status is 'processing_completed' in each instance. The component is installed regardless of initial starting_stock, as evidenced by varying pre-call states including 'glyph_ready', 'runtime_ready', and 'empty' starting conditions. The action's success is confirmed by 18 'publication_accepted' submissions across 19 cases, with 'font_ready' consistently present in available_outputs post-installation.

## CU08-009

The action 'install_glyph' was executed for work_order_id 'CU08-R01', adding 'glyph_ready' to available_outputs and decrementing work_units by 1 (from 11 to 10) and remaining_calls by 1 (from 13 to 12). This operation successfully completed without failure, confirming 'glyph_ready' is now available. The immediate effect aligns with the required_output 'glyph_ready' for this work order. A testable hypothesis: installing 'glyph_ready' is necessary for work orders requiring it, and the system correctly processes this action when pre-call inventory includes 'runtime_ready' and sufficient work_units (11).

## CU08-010

The action 'install_layout' adds 'layout_ready' to available_outputs when it is not present, consuming 1 work_unit and reducing remaining_calls by 1. Success depends on 'layout_ready' being absent pre-installation. However, two in_bucket predictions contradict the expected 'processing_completed' outcome, suggesting inconsistent dependencies. The hypothesis that 'runtime_ready' is necessary for 'install_layout' is unsupported, as 'layout_ready' was added in cases where 'runtime_ready' was not present. Required_output 'layout_ready' is confirmed as a direct product of the action, but prerequisites remain uncertain. Submission acceptance hinges on all required_outputs being present, with no clear exceptions. The revised rule acknowledges 'layout_ready' as a direct output of 'install_layout' but leaves unresolved whether 'runtime_ready' is a prerequisite, as evidence contains conflicting outcomes. Uncertainty persists about indirect dependencies and work_unit consumption in edge cases.

## CU08-011

The action 'install_pdf' does not depend on 'runtime_ready' in starting_stock. While two cases (CU08-R01 and CU08-R09) successfully installed PDF, counterexamples show installations occurred without 'runtime_ready' (e.g., CU08-R09) and with 'runtime_ready' but failed (e.g., CU08-R01). This contradicts the hypothesis that 'runtime_ready' is necessary. The required_output 'pdf_ready' is validated independently of starting_stock prerequisites. Installations succeed when the component is locked and no prerequisites are missing, but 'runtime_ready' is not a guaranteed prerequisite. Uncertainty remains about other unobserved factors affecting success. The revised rule: 'install_pdf' is valid as long as the component is locked and no other prerequisites are missing, regardless of 'runtime_ready' presence.

## CU08-012

Install Preview component for work order CU08-R11, adding preview_ready to available_outputs with remaining_calls=7 and work_units=5. The installation succeeded (processing_completed) and was later submitted (publication_accepted) as the required_output was met. Pre-call inventory included font_ready, glyph_ready, runtime_ready, screen_ready, and text_ready; no missing prerequisites. Hypothesis: The presence of required_output and sufficient work_units (5) enabled successful processing and submission. However, the counterexample shows that installation voided (candidate_void) despite required_output and work_units=5. Work_units decreased by 3, not 5, and submission failed. The revised rule must account for exact work_units usage (5) and ensure no unintended reductions. Required_output is necessary but not sufficient without verifying work_units are precisely allocated for the installation. Uncertainty remains about how work_units are tracked during installation.

## CU08-013

Install Print component to achieve print_ready output, consuming 1 work unit and 1 remaining call. The action added 'print_ready' to available_outputs, reducing work_units from 5 to 4 and remaining_calls from 7 to 6. Submission of the work order with print_ready was accepted, confirming the required_output is met. The hypothesis is that the pre-call inventory (available_outputs containing font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready) and the install_print action with work_order_id 'CU08-R13' predict the processing_completed status and publication_accepted outcome.

## CU08-014

The action 'install_raster' was executed four times across separate work orders (CU08-R01, CU08-R09, CU08-R13, CU08-R15), each time adding 'raster_ready' to available_outputs. Each installation reduced remaining_calls by 1 and work_units by 1, with no conflicts or failures. The pre-call inventory for each case lacked 'raster_ready', and the post-installation state confirmed its addition. All submissions for these work orders were accepted, indicating successful completion of the required_output 'raster_ready' in each case. The immediate effect was the permanent addition of 'raster_ready' to the available_outputs set, with no removals or voids. A testable hypothesis: installing 'raster_ready' adds it to available_outputs when not already present, given the pre-call absence in all four cases.

## CU08-015

The action 'install_runtime' was executed across 10 work orders (Font, Glyph, Layout, PDF, Preview, Print, Raster, Screen, Text, and another unspecified case), each requiring 'runtime_ready' for their respective 'required_output'. In 8 cases, 'runtime_ready' was added to available_outputs, reducing remaining_calls and work_units by 1, with 'processing_completed' status. One case (the first in_bucket entry) had a null prediction, but all others matched expected outcomes. The submission tool accepted all 10 work orders, confirming 'runtime_ready' as a shared dependency. While one case remains uncertain (possibly due to missing prerequisites or unobserved variables), the consistent installation and acceptance across 9 cases validate 'runtime_ready' as a necessary component for all work orders. The hypothesis holds, with the exception of one unverified instance.

## CU08-016

The action 'install_screen' was executed for work orders CU08-R06, CU08-R08, CU08-R11, CU08-R14, CU08-R16, and CU08-R17. Each call added 'screen_ready' to available_outputs, reduced remaining_calls by 1, and consumed 1 work_unit. Pre-call inventory included 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready' (missing 'screen_ready' in some cases). All installations resulted in 'processing_completed' with no failures. Submissions for CU08-R11 and CU08-R17 were accepted, confirming 'screen_ready' met their required_output. The key prerequisite was the availability of 'runtime_ready' from starting_stock, though no direct dependency on other outputs was confirmed.

## CU08-017

The action 'install_text' adds 'text_ready' to available_outputs and reduces resources, but its necessity depends on the work order's required_output. In the Text work order (CU08-R19), 'text_ready' was required and successfully submitted, confirming it as a prerequisite. However, in other work orders without 'text_ready' in their required_output, installing it may be unnecessary, though the evidence does not explicitly show failures. The consistency of 'install_text' across multiple orders suggests it is a standard action, but its sufficiency or necessity varies by context. Uncertainty remains about whether 'text_ready' is universally required or only applicable to specific work orders, as the evidence lacks clear counterexamples or repeated failures in non-Text cases.
