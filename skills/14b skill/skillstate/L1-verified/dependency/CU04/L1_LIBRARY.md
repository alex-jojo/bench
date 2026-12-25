# L1 Skill Library

## CU04-001

The install_export action failed in both cases due to a missing processing prerequisite, as evidenced by the 'missing_processing_prerequisite' reason in the feedback. The immediate effect was the voiding of the candidate (candidate_voided: true), a reduction in remaining calls (-1) and work units (-1). The available_outputs before the action did not include 'export_ready', which was the required_output. The hypothesis is that the absence of 'export_ready' in available_outputs and the lack of necessary prerequisites (e.g., missing dependencies like 'layout_ready' in CU04-R02 or other unlisted components) caused the operation to fail with a candidate_void status. This aligns with the condition_statistics showing 'export_ready' was never present in available_outputs prior to the action.

## CU04-002

The action `install_pdf` was executed in cases where `pdf_ready` was not present in the available outputs, leading to a `candidate_void` status due to a missing prerequisite. The immediate effect was the voiding of the work order, with no outputs added or removed, as the installation could not proceed without the required component. The hypothesis is that the absence of `pdf_ready` in the pre-call inventory (confirmed in all cases) caused the failure, as the installation of PDF requires `pdf_ready` to be absent and the operation to be valid. This aligns with the rule that installing a component with missing prerequisites voids the image.

## CU04-003

The action `install_preview` was attempted for work order `CU04-R12`, but it failed with a `candidate_void` status due to a missing processing prerequisite. Before the call, the available outputs included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but `preview_ready` was absent. The installation of Preview likely required an unmet dependency, as the feedback explicitly cited a missing prerequisite. The immediate effect marked the work order as ended, reduced remaining calls by 1, and consumed 1 work unit. The hypothesis is that the absence of a required component (e.g., a base dependency not listed in starting_stock) caused the failure, as the available outputs did not include `preview_ready` or any other prerequisites for Preview installation.

## CU04-004

```json
{
  "action": "install_print",
  "arguments": {"work_order_id": "CU04-R06"},
  "immediate_effect": {
    "operation_status": "candidate_void",
    "removed_outputs": ["glyph_ready"],
    "added_outputs": [],
    "resource_costs": {"remaining_calls": -1, "work_units": -1}
  },
  "prerequisites": {
    "missing": ["layout_ready", "preview_ready"],
    "confirmed_absent": ["export_ready", "pdf_ready"]
  },
  "hypothesis": "The install_print action failed due to missing prerequisites (layout_ready, preview_ready) and unmet required_output (print_ready). The candidate_void status reflects irreversible failure from attempting installation without dependencies, as evidenced by the absence of layout_ready in CU04-R06's available_outputs and the feedback reason 'missing_processing_prerequisite'."
}
```

## CU04-005

The action `install_raster` failed with `candidate_void` due to `missing_processing_prerequisite`, as the required outputs for raster installation (e.g., `layout_ready`, `screen_ready`) were absent in the starting_stock. The available_outputs included `runtime_ready` but lacked dependencies like `layout_ready` (in CU04-R16) or `screen_ready` (in CU04-R20), which are prerequisites for `install_raster`. The immediate effect was `candidate_voided: true`, `work_order_ended: true`, and `work_units: -1`. The hypothesis is that `install_raster` requires unmet dependencies not present in the initial available_outputs, confirmed by the absence of `layout_ready`/`screen_ready` in the starting_stock.

## CU04-006

The action `install_export` was executed with work_order_id `CU04-R01`, adding `export_ready` to available_outputs. This succeeded because the pre-call inventory included all prerequisites (font_ready, glyph_ready, etc.), and the operation consumed 1 work unit and 1 call. Submission later accepted the deliverable `export_ready` as required. Hypothesis: `install_export` succeeds when `export_ready` is not already present and prerequisites (font_ready, glyph_ready, etc.) are available, consuming 1 work unit and 1 call.

## CU04-007

The action 'install_font' was executed across multiple work orders, adding 'font_ready' to available outputs while decrementing 'work_units' by 1 and 'remaining_calls' by 1. Prerequisites included the absence of 'font_ready' in the pre-call inventory and sufficient work units (≥1). Immediate effects included 'font_ready' being added to available_outputs, with no outputs removed. Subsequent submissions (e.g., 'submit_installation') succeeded when the required_output (e.g., 'font_ready', 'layout_ready') was present in available_outputs, resulting in 'publication_accepted'. Hypothesis: 'install_font' succeeds if 'font_ready' is not already present and work_units ≥1, and submission succeeds if the required_output matches the installed component. Resource costs: 1 work unit and 1 remaining call per installation.

## CU04-008

The action `install_glyph` successfully adds `glyph_ready` to available outputs, consuming one work unit and reducing remaining calls by one. This occurs regardless of whether `runtime_ready` is pre-existing, as evidenced by cases with varying starting_stock. Prerequisites include a valid work_order_id and sufficient resources, with no strict dependency on prior outputs. The immediate effect is consistent across all cases, indicating that `install_glyph` is a standalone operation that does not require other components to be installed first. Resource costs are predictable: work_units decrease by 1, and remaining_calls decrease by 1. The hypothesis is that `install_glyph` succeeds when the work_order is correctly initialized and resources are available, with no mandatory prerequisites beyond the initial setup.

## CU04-009

The action `install_layout` consistently produces `layout_ready` across multiple work orders, consuming one call and one work unit per execution. Submissions were accepted when `layout_ready` was present in available_outputs, regardless of the target (e.g., `export_ready` or `layout_ready`). Prerequisites are not explicitly tied to the required_output, as `layout_ready` is added irrespective of the target. Resource costs are minimal (1 call, 1 work unit), and no irreversible failures occurred. The hypothesis is that `install_layout` serves as a general preparatory step, not strictly required for all targets but commonly used. Acceptance depends on final output readiness rather than intermediate steps, with uncertainty about direct dependencies when outcomes are tied or unobserved.

## CU04-010

```json
{
  "skill": "The install_pdf action successfully added `pdf_ready` to available_outputs in all cases (CU04-R01, CU04-R09, CU04-R13, CU04-R15), consuming 1 remaining_call and 1 work_unit per execution. Submissions for each work_order_id (e.g., CU04-R01 targeting `export_ready`, CU04-R09 targeting `pdf_ready`) were accepted after installation, confirming `pdf_ready` met the required_output for its respective work order. The hypothesis: Installing PDF when `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready` are present (as in all cases) predicts processing_completion and publication_acceptance, provided no prerequisites are missing."
}
```

## CU04-011

The `install_preview` action successfully added `preview_ready` to available outputs in both cases, consuming 1 work unit and 1 remaining call. This succeeded despite varying initial states: CU04-R11 started with no pre-installed components, while CU04-R14 already had `font_ready`, `glyph_ready`, and `runtime_ready`. The operation status was `processing_completed` in both, with no irreversible failure. Submission in CU04-R11 later achieved `publication_accepted`, but CU04-R14's submission status remains unrecorded. The hypothesis is that `install_preview` succeeds when prerequisites (no prior conflict) are met, regardless of unrelated components like `font_ready` or `layout_ready`.

## CU04-012

The action `install_print` with work_order_id `CU04-R13` successfully added `print_ready` to available_outputs, consuming one work unit and one remaining call. Prerequisites included the pre-existing `runtime_ready` (from starting_stock) and sufficient resources (work_units: 5 → 4, remaining_calls: 7 → 6). No missing inputs or irreversibility were reported. The submission via `submit_installation` later accepted the deliverable `print_ready`, confirming task success. Hypothesis: The presence of `runtime_ready` and unexhausted resources enabled `install_print` to complete, satisfying the required_output and allowing submission acceptance.

## CU04-013

The action `install_raster` succeeds when `runtime_ready` and `pdf_ready` are present, along with `work_units` ≥ 1. Counterexamples show failures when `pdf_ready` is absent despite sufficient `runtime_ready` and `work_units`, indicating it is a necessary prerequisite. However, uncertainty remains about whether other components (e.g., `layout_ready`) might also be required, as their presence or absence in examples is uncorrelated with success. Submission acceptance depends on `required_output` being in `available_outputs`, but dependencies between components remain unconfirmed due to limited evidence.

## CU04-014

The action `install_runtime` with argument `work_order_id` was executed across multiple cases (e.g., CU04-R01 to CU04-R19), each starting with an empty `available_outputs` and 11 `work_units`. The immediate effect added `runtime_ready` to `available_outputs`, reduced `remaining_calls` by 1, and consumed 1 `work_unit`, resulting in `processing_completed`. The hypothesis: When `available_outputs` is empty and `work_units` ≥ 1, installing `Runtime` successfully adds `runtime_ready` and deducts 1 call/unit. No prerequisites were inferred beyond the initial state, as the operation succeeded despite varying `required_output` targets (e.g., `export_ready`, `font_ready`). Resource costs were confirmed (1 call, 1 work unit) and no failures were recorded.

## CU04-015

The action `install_screen` was executed with the argument `work_order_id` set to the respective case ID. This action successfully added `screen_ready` to the available outputs, decreased `remaining_calls` and `work_units` by 1, and marked the operation as `processing_completed`. Prerequisites included the absence of `screen_ready` in the pre-call inventory and sufficient resources (work_units ≥ 1, remaining_calls ≥ 1). The immediate effect was consistent across all cases, confirming that `install_screen` does not require prior components like `glyph_ready` or `runtime_ready` but depends on the absence of its own output. Submissions in cases like `CU04-R17` and `CU04-R11` succeeded when `screen_ready` or `preview_ready` were present, respectively, aligning with the required output for each work order. The hypothesis is that `install_screen` succeeds if `screen_ready` is not already present and resources are available, with no evidence of missing prerequisites in the provided cases.

## CU04-016

The action 'install_text' with argument bindings {'work_order_id': 'CU04-R01'} was executed, adding 'text_ready' to available_outputs. Immediate effect: processing_completed, with 'text_ready' added, remaining_calls decreased by 1, and work_units decreased by 1. Prerequisites included runtime_ready in some cases but were not universally required. The operation succeeded without voiding the image, and subsequent submission for 'export_ready' was accepted. Resource costs were 1 call and 1 work unit. No failures or unknown prerequisites were recorded in this case.
