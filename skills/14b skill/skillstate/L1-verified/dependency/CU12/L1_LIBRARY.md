# L1 Skill Library

## CU12-001

The install_export action failed due to a missing prerequisite, confirmed by the 'missing_processing_prerequisite' reason. In both scenarios, 'export_ready' was unmet despite available outputs like font_ready, glyph_ready, and runtime_ready. The counterexample shows that even with additional components (layout_ready, pdf_ready), the failure persisted, indicating the prerequisite is not listed in available_outputs. The exact nature of the missing prerequisite remains uncertain, as no explicit dependency is documented in the provided evidence. The failure is tied to unmet conditions beyond the listed available_outputs, leaving the specific requirement unresolved.

## CU12-002

The install_pdf action failed due to a missing prerequisite, as the required Font component was not present in the available_outputs before the installation attempt. The candidate_void status indicates the work order ended irreversibly, with no outputs added and work_units and remaining_calls decremented. The hypothesis is that the Font component's absence in available_outputs (confirmed in CU12-R04) directly caused the failure, as the PDF installation depends on Font being ready.

## CU12-003

The action `install_preview` failed in all cases due to a missing processing prerequisite, resulting in `candidate_void` status. The immediate effect included setting `candidate_voided` to true, decrementing `work_units` and `remaining_calls`, and ending the work order. The available outputs before the action lacked necessary dependencies (e.g., `layout_ready` or `raster_ready` in some cases), though `runtime_ready` was present. The failure aligns with the `missing_processing_prerequisite` reason, indicating that the Preview component requires unmet prerequisites not listed in the starting stock or available outputs. The hypothesis is: **`install_preview` fails when required prerequisites (e.g., layout or raster components) are absent from the available outputs, even if `runtime_ready` is present.**

## CU12-004

The install_print action failed due to a missing prerequisite, as the required output 'print_ready' was not present in the available_outputs before the call. The operation resulted in 'candidate_void', ending the work order. The hypothesis is that the installation of Print requires a prerequisite not met, such as an uninstalled dependency, leading to the void status and no addition of 'print_ready' to the available outputs.

## CU12-005

The `install_screen` action failed due to a missing prerequisite, resulting in a `candidate_void` status. In both cases (CU12-R18 and CU12-R20), the available outputs before the call included `runtime_ready`, `font_ready`, and `glyph_ready`, but lacked `screen_ready` or other dependencies required for the Screen component. The operation consumed 1 work unit and reduced remaining calls by 1, but no outputs were added. The failure was recorded as `missing_processing_prerequisite`, confirming that the Screen installation could not proceed without its required inputs. The hypothesis is that `install_screen` requires `screen_ready` as a prerequisite, which was absent in the available outputs, leading to the voided operation.

## CU12-006

The action `install_export` with work_order_id `CU12-R01` was executed when the available_outputs included `font_ready`, `glyph_ready`, `layout_ready`, `pdf_ready`, and `runtime_ready`, but `export_ready` was absent. The operation consumed 1 work unit and 1 remaining call, adding `export_ready` to available_outputs. Submission of `export_ready` via `submit_installation` succeeded, confirming the required output was met. Pre-call inventory confirmed no prior `export_ready`, and post-call state showed its addition. The processing completed without irreversible failure, and the deliverable was accepted.

## CU12-007

The `install_font` action successfully added `font_ready` to available_outputs in all cases, requiring pre-existing `glyph_ready` and `runtime_ready` (confirmed in 19/19 cases). It consumed 1 work unit and 1 remaining call per execution. Submissions targeting `font_ready` were accepted (100% success rate) when `font_ready` was present, with no observed prerequisites beyond initial stock conditions.

## CU12-008

The action `install_glyph` was executed across multiple work orders, consistently producing `glyph_ready` in available_outputs upon processing completion. Prerequisites included a valid work_order_id and sufficient resources (remaining_calls and work_units). Immediate effects included adding `glyph_ready` to available_outputs, decrementing remaining_calls and work_units by 1. Submissions succeeded only when all required outputs (e.g., `export_ready`, `font_ready`) were met, with no direct dependency on `glyph_ready` for submission except in cases where it was the sole required output. The hypothesis: `install_glyph` succeeds when runtime_ready is present or absent, but submission requires additional components (e.g., `export_ready`) to be installed and available.

## CU12-009

The `install_layout` action was executed across multiple work orders, adding `layout_ready` to available_outputs upon successful processing. Prerequisites included existing outputs like `font_ready`, `glyph_ready`, and `runtime_ready` (with `text_ready` sometimes present). Immediate effects included decrementing `remaining_calls` and `work_units` by 1. Submissions succeeded when `required_output` matched the installed component (e.g., `layout_ready` for Layout installation), confirming that `layout_ready` fulfilled the target. Hypothesis: `install_layout` succeeds if `runtime_ready` is present and no prior installation conflicts exist, with resource costs deducted regardless of submission outcome.

## CU12-010

Install PDF when required_output is pdf_ready and available_outputs lacks pdf_ready, with sufficient work_units and remaining_calls. The action adds pdf_ready to available_outputs, decrements remaining_calls and work_units by 1 each. Submission succeeds if required_output matches the added output. Hypothesis: Processing completes when pdf_ready is installed and prerequisites (no prior pdf_ready, available resources) are met, leading to publication acceptance if required_output is satisfied.

## CU12-011

The action `install_preview` with work_order_id `CU12-R11` was executed, adding `preview_ready` to available_outputs. Prerequisites included existing outputs like `font_ready`, `glyph_ready`, and others, confirmed by the initial state. The operation consumed 1 remaining call and 1 work unit, transitioning from `processing_completed` to a successful submission (`publication_accepted`) via `submit_installation`. The required output `preview_ready` was met, and submission accepted the deliverable. Hypothesis: The installation succeeded because prerequisites were present, and submission validated the completed output without voiding the image.

## CU12-012

The action `install_print` succeeds only if `raster_ready` is present in available_outputs, alongside sufficient resources (work_units ≥1, remaining_calls ≥1). The original example had `raster_ready` and succeeded, while counterexamples lacked it and failed despite sufficient resources, indicating `raster_ready` is a necessary prerequisite. The hypothesis must now include this condition to predict processing completion and publication acceptance. Other components like `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` were present in both cases but did not affect the outcome. Uncertainty remains about whether other components might also be required, but current evidence points to `raster_ready` as the critical factor.

## CU12-013

The action `install_raster` was executed with prerequisites: `available_outputs` did not contain `raster_ready`, and `work_units`/`remaining_calls` were sufficient (≥1). Immediate effect: `raster_ready` was added to `available_outputs`, `work_units` and `remaining_calls` each decreased by 1. Submissions succeeded when `required_output` (e.g., `preview_ready`, `print_ready`) was present in `available_outputs` post-installation, confirming `publication_accepted`. Hypothesis: `install_raster` succeeds if `raster_ready` is absent and resources are available; submission acceptance depends on `required_output` being met in `available_outputs`.

## CU12-014

The action `install_runtime` adds `runtime_ready` to available_outputs, consumes one call and one work unit. This installation is a prerequisite for subsequent components, enabling their installation and eventual submission. Immediate effect: `runtime_ready` is added, with no removals. Hypothesis: The presence of `runtime_ready` is necessary for other components (e.g., Export, Font) to be installed, allowing submission when their respective `required_output` is met. Resource costs are minimal (1 call, 1 work unit), and the operation succeeds only if no prior installation conflicts exist. Submission acceptance depends on the presence of the target `required_output` (e.g., `export_ready`), which may require additional installations not shown here.

## CU12-015

The action `install_screen` succeeds when `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, and `text_ready` are present in the inventory, and `work_units` ≥ 1. The required_output does not need to match `screen_ready` for success (as in CU12-R11). The counterexample confirms that missing any of these prerequisites (e.g., `raster_ready` or `text_ready`) leads to failure despite sufficient work_units. Uncertainty remains whether all five prerequisites are strictly necessary or if some are redundant, but the evidence supports their collective presence as a condition.

## CU12-016

The action `install_text` was executed across multiple work orders, successfully adding `text_ready` to the available outputs in all cases. Prerequisites included the absence of `text_ready` and sufficient work units (1 consumed per call). The immediate effect was `text_ready` being added, with `remaining_calls` and `work_units` each decremented by 1. Hypothesis: `install_text` succeeds when `text_ready` is not already present and work units are available, regardless of other components like `runtime_ready`. Testable condition: When `text_ready` is missing and work_units ≥ 1, `install_text` adds `text_ready`, reduces `remaining_calls` and `work_units` by 1, and does not void the image.
