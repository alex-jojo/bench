# L1 Skill Library

## CU08-001

The action `install_export` with argument `work_order_id` resulted in `candidate_void` due to `missing_processing_prerequisite`. Immediate effects: `work_order_ended` and `candidate_voided` set to true; `work_units` decreased by 1, `remaining_calls` by 1. Pre-call inventory showed `available_outputs` lacked `export_ready`, required for success. Hypothesis: Absence of `export_ready` in `available_outputs` (confirmed in both cases) caused the failure, as `install_export` depends on unmet prerequisites (e.g., missing dependencies or locked release status). Resource costs: 1 work unit consumed. Submission not attempted; deliverable `export_ready` remained unfulfilled.

## CU08-002

The action `install_pdf` was executed in three cases (CU08-R04, CU08-R10, CU08-R16) with varying pre-call inventories, but all resulted in `candidate_void` due to missing prerequisites. In each case, the required output (`font_ready`, `pdf_ready`, or `raster_ready`) was not present in `available_outputs` before the call, violating the rule that installation requires unmet prerequisites to be voided. The immediate effect was: **`candidate_voided` set to `true`**, **`work_order_ended` set to `true`**, **`work_units` decreased by 1**, and **`remaining_calls` decreased by 1**. The `install_pdf` action failed because `pdf_ready` was not in `available_outputs` (e.g., in CU08-R10, `available_outputs` included only `font_ready`, `glyph_ready`, and `runtime_ready`). Resource costs were applied, but no outputs were added or removed. The hypothesis: `install_pdf` fails when `pdf_ready` is not in `available_outputs` and no prior installation of dependencies (e.g., `runtime_ready` alone is insufficient) is confirmed.

## CU08-003

The action `install_preview` failed with a `candidate_void` status due to a missing prerequisite. The required output `preview_ready` was not present in the initial `available_outputs` (which included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`), violating the dependency requirement for Preview installation. This caused the work order to end (`work_order_ended: true`), marked `candidate_voided: true`, and consumed 1 remaining call and 1 work unit. The starting stock confirmed `runtime_ready` was present but did not include `preview_ready`, which is necessary for the installation. The failure aligns with the feedback reason `missing_processing_prerequisite`, as `preview_ready` was neither in the initial state nor produced by prior operations.

## CU08-004

The install_print action was attempted in two cases (CU08-R06 and CU08-R14) where the required_output was glyph_ready and print_ready respectively. Both cases shared the same initial state: available_outputs included runtime_ready, font_ready, glyph_ready, screen_ready, and text_ready, but not print_ready. The action resulted in candidate_void due to a missing_processing_prerequisite, as evidenced by the feedback indicating the task failed for lacking a necessary component. The immediate effect was the work_order_ended flag being set to true, remaining_calls reduced by 1, and work_units decreased by 1. The hypothesis is that the missing prerequisite (likely print_ready or a dependency not present in available_outputs) caused the installation to void the candidate, as the system could not fulfill the requirement for print_ready without prior installation of dependent components.

## CU08-005

The action `install_raster` was attempted with work_order_id `CU08-R20`, but it failed with `candidate_void` due to a missing processing prerequisite. The pre-call inventory included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` (from `starting_stock`), yet the installation required an unmet dependency. This voided the candidate status, reduced `remaining_calls` by 1, and consumed 1 work unit. The hypothesis is that the missing prerequisite (not explicitly named in evidence) invalidated the operation, even though `text_ready` was already present as the required output. The submission tool `submit_installation` was available but unused, as the order ended prematurely.

## CU08-006

The action `install_screen` with work_order_id `CU08-R18` failed due to a missing prerequisite, resulting in `candidate_void`. Before the call, the available_outputs were `['glyph_ready', 'runtime_ready']`, but `font_ready` (a potential dependency) was absent. The operation consumed 1 work unit and reduced remaining_calls by 1. The state transitioned to `work_order_ended: true` and `candidate_voided: true`, with `available_outputs` losing all entries post-failure. The failure reason was explicitly recorded as `missing_processing_prerequisite`, though no direct dependency rule was inferred from the goal alone. The hypothesis is that `font_ready` or another unlisted prerequisite was required but missing, as evidenced by the pre-call inventory and the terminal outcome.

## CU08-007

The action `install_export` was executed with work_order_id `CU08-R01`, adding `export_ready` to available_outputs. Pre-call inventory confirmed `runtime_ready` and other components were present, but `export_ready` was absent. The operation consumed 1 call and 1 work unit, transitioning from `processing_completed` to `publication_accepted` upon submission. The required output `export_ready` was fulfilled, satisfying the target 'Deliver the workstation with Export ready for use.' No prerequisites were missing, and the submission succeeded as the deliverable matched the required_output. Hypothesis: The installation succeeded because `export_ready` was the sole required output, and its addition via `install_export` directly enabled submission acceptance.

## CU08-008

The action `install_font` successfully added `font_ready` to available outputs, decrementing `remaining_calls` and `work_units` by 1. No prerequisites were required, as it succeeded even when `runtime_ready` was absent in some cases. Immediate effect: `font_ready` added; resources reduced. Hypothesis: `install_font` operates independently of prior components, validated by consistent `processing_completed` across varied starting states.

## CU08-009

The action `install_glyph` with argument `work_order_id` (e.g., CU08-R01) successfully adds `glyph_ready` to `available_outputs` and deducts 1 from `remaining_calls` and `work_units`. Immediate effect: `operation_status` is `processing_completed`, with no prior prerequisites beyond `runtime_ready` (present in starting_stock for 10/19 cases). Resource costs: `work_units` and `remaining_calls` decrease by 1. Submission acceptance (`publication_accepted`) occurs later, contingent on full required_output fulfillment (e.g., `export_ready` in CU08-R01). Hypothesis: `install_glyph` succeeds when `runtime_ready` is preloaded, without requiring other components, and consumes 1 work unit and call.

## CU08-010

The `install_layout` action successfully added `layout_ready` to available outputs, consuming one remaining call and one work unit. Prerequisites included the presence of `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` in the pre-call inventory, with `runtime_ready` explicitly noted in starting_stock for some cases. The installation succeeded without voiding the image, enabling subsequent submissions (e.g., `submit_installation`) to accept the deliverable when `layout_ready` was the required output. Hypothesis: Installing Layout requires only that runtime_ready is present and no conflicting components are missing, with resource costs fixed at -1 call and -1 work unit per execution.

## CU08-011

The action `install_pdf` successfully added `pdf_ready` to available outputs in both cases, consuming one work unit and one remaining call. Submissions were accepted when `pdf_ready` matched the required output, with no conflicts observed. The hypothesis is that installing PDF alone suffices if prerequisites (like `runtime_ready` in CU08-R01) are already present, but the second case (CU08-R09) shows it can also succeed without prior components, suggesting `pdf_ready` is self-sufficient. Resource costs were consistent: one work unit and one call per installation, with submissions confirmed as `publication_accepted` when the target output was met.

## CU08-012

```json
{
  "skill": "The install_preview action was executed with work_order_id CU08-R11, adding 'preview_ready' to available_outputs. This consumed 1 remaining_call and 1 work_unit. The submission via submit_installation succeeded with publication_accepted, confirming 'preview_ready' met the required_output. The hypothesis is that the action succeeded because the prerequisite (available_outputs before install) included all necessary components except 'preview_ready', which was then installed."
}
```

## CU08-013

The action `install_print` with work_order_id `CU08-R13` successfully added `print_ready` to available_outputs, reducing remaining_calls by 1 and work_units by 1. Pre-call inventory included `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, and `text_ready` but not `print_ready`. The submission tool `submit_installation` later accepted the deliverable `print_ready`, confirming the required output. Resource costs: remaining_calls (7 → 6), work_units (5 → 4). Hypothesis: Installing Print when `print_ready` is the sole required output and prerequisites (e.g., `layout_ready`, `runtime_ready`) are present predicts `processing_completed` and `publication_accepted`.

## CU08-014

The `install_raster` action successfully added `raster_ready` to available_outputs in all cases, consuming one work unit and one remaining call. This operation succeeded because the prerequisite `runtime_ready` (present in starting_stock for CU08-R01 and implicitly in others) was already available. Submissions were accepted when the required_output (e.g., `export_ready`, `pdf_ready`, `print_ready`, or `raster_ready`) was fulfilled independently of raster installation. The hypothesis is: `install_raster` succeeds if `runtime_ready` is present and no prior installation of `raster_ready` exists, adding it to available_outputs and allowing submission if the required_output is otherwise satisfied.

## CU08-015

The action `install_runtime` was executed with the argument `work_order_id` bound to each case's initial work order. The immediate effect was adding `runtime_ready` to available outputs, decrementing `remaining_calls` and `work_units` by 1. All cases confirmed `processing_completed` with no failures. Subsequent submissions for required outputs (e.g., `font_ready`, `glyph_ready`) succeeded after `runtime_ready` was present, indicating `runtime_ready` is a prerequisite but not a direct deliverable. Resource costs were minimal (1 work unit, 1 call). The hypothesis: `runtime_ready` enables subsequent component installations but does not alone satisfy delivery targets; each required output must be explicitly installed and submitted.

## CU08-016

The action `install_screen` with argument `work_order_id` was executed across multiple cases (e.g., CU08-R06, CU08-R11), adding `screen_ready` to `available_outputs` and decrementing `remaining_calls` and `work_units` by 1. Pre-call inventory included `runtime_ready` (in 4/6 cases) and other outputs like `font_ready`, `glyph_ready`, or `text_ready`, but no explicit prerequisites for `install_screen` were enforced. Immediate effect: `screen_ready` was added, with `operation_status` as `processing_completed`. Submissions in CU08-R11 and CU08-R17 succeeded (`publication_accepted`) after `preview_ready` and `screen_ready` were met, respectively, though submission logic was separate from the installation action.

## CU08-017

The action `install_text` successfully adds `text_ready` to the available outputs when executed, provided the work order hasn't been voided and sufficient work units remain. Prerequisites include the presence of `runtime_ready` (or other components like `glyph_ready`/`font_ready` in some cases) in the starting stock, though this isn't strictly enforced as `text_ready` was added even when `runtime_ready` was absent. Immediate effects include consuming one work unit, one remaining call, and adding `text_ready` to `available_outputs`. The hypothesis: `install_text` succeeds if the work image isn't voided, resources are available, and the required output (`text_ready`) isn't already present, with no explicit dependency on prior components beyond the initial stock.
