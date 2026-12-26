# L1 Skill Library

## CU01-001

The install_export action was attempted in two cases (CU01-R02 and CU01-R14), both resulting in **candidate_void** due to **missing_processing_prerequisite**. Pre-call inventory for CU01-R02 included `glyph_ready`, `raster_ready`, and `runtime_ready`, while CU01-R14 had additional `font_ready` and `text_ready`. Despite these outputs, the Export component's installation failed, indicating a missing prerequisite not explicitly listed in available_outputs. The operation consumed one work unit and reduced remaining_calls by 1, but no output (`export_ready`) was added. The failure suggests Export depends on an unmet condition (e.g., a component not present in starting_stock or a dependency chain not fulfilled). The hypothesis is that the prerequisite (e.g., a base component like `font_ready` or `print_ready`) was absent or unverified in the pre-call state, leading to irreversible voiding of the work order.

## CU01-002

The action `install_pdf` resulted in `candidate_void` due to missing prerequisites. In all cases, the required output (`pdf_ready`) was not present in `available_outputs`, and the installation attempt failed because necessary dependencies (e.g., `layout_ready`, `export_ready`) were absent. The pre-call inventory showed `runtime_ready` but no other components critical for PDF installation. Resource costs included `-1 work_unit` and `-1 remaining_call`. The failure status `missing_processing_prerequisite` confirms that the action could not proceed without unmet dependencies. The hypothesis is: **Installing `pdf_ready` requires unmet prerequisites (e.g., `layout_ready`, `export_ready`) not present in the initial `available_outputs`, leading to `candidate_void` when `install_pdf` is executed.**

## CU01-003

The install_preview action failed in all cases due to a missing processing prerequisite, as indicated by the candidate_void status. The pre-call available_outputs in each case did not include the necessary component(s) required for Preview installation, leading to the voided operation. Specifically, in CU01-R06, glyph_ready was present but the operation still failed, suggesting that Preview might require an absent dependency (e.g., layout_ready or raster_ready). In CU01-R12, the absence of glyph_ready and layout_ready likely contributed to the failure. The hypothesis is that the install_preview action requires a specific combination of components (e.g., layout_ready and runtime_ready) that were not fully present in the available_outputs before execution, resulting in the recorded missing_processing_prerequisite error.

## CU01-004

The action `install_screen` was attempted with work_order_id `CU01-R18`, but it resulted in `candidate_void` due to a `missing_processing_prerequisite`. The immediate effect included ending the work order, reducing `work_units` by 1, and removing `raster_ready` from `available_outputs`. The prerequisite for `install_screen` was not met despite `runtime_ready` and `glyph_ready` being present, suggesting a dependency on an unlisted or uninstalled component. The hypothesis is that a required component (e.g., `layout_ready` or `print_ready`) was absent, though the evidence does not explicitly confirm this. The observed failure aligns with the feedback `missing_processing_prerequisite`, but the exact missing input remains unresolved.

## CU01-005

The action `install_export` was executed with work_order_id `CU01-R01`, adding `export_ready` to available_outputs while decrementing `remaining_calls` by 1 and `work_units` by 1. This succeeded because the prerequisite `export_ready` was absent in the initial state (starting_stock: no ready components) but other components (`font_ready`, `glyph_ready`, etc.) were present. The submission via `submit_installation` was accepted, as `export_ready` fulfilled the required_output. Immediate effects: `export_ready` added; `work_units` (5 → 4), `remaining_calls` (7 → 6). No inventory conflicts or voids occurred. The hypothesis: `install_export` succeeds when `export_ready` is not already present and sufficient work_units remain, which was true here (pre-call: `work_units` = 5 ≥ 1).

## CU01-006

The `install_font` action successfully added `font_ready` to available_outputs in all cases, consuming 1 remaining_call and 1 work_unit each time. No prerequisites were missing, as the Font component was not pre-installed. The operation succeeded when the Font component was absent and sufficient work_units were available. Immediate effect: `font_ready` added, with resource deltas of -1 remaining_call and -1 work_unit. Hypothesis: `install_font` succeeds if `font_ready` is not already present and work_units ≥ 1.

## CU01-007

The action `install_glyph` was executed with the argument `work_order_id` bound to various case IDs (e.g., CU01-R01 to CU01-R20). The immediate effect added `glyph_ready` to `available_outputs`, decreased `remaining_calls` by 1, and reduced `work_units` by 1 in all cases. Prerequisites included the presence of `runtime_ready` in some cases (e.g., CU01-R02) or its absence (e.g., CU01-R01), but the installation succeeded regardless. The operation status was `processing_completed` in all instances, with no recorded failures. Resource costs were consistent: 1 call and 1 work unit consumed per installation. The hypothesis is that `install_glyph` succeeds if the image is not voided and has sufficient resources, independent of prior `runtime_ready` status, as `glyph_ready` is a supplier-locked component installed directly.

## CU01-008

The action `install_layout` with argument `work_order_id` successfully added `layout_ready` to available outputs, consuming 1 work unit and 1 remaining call. This occurred when the pre-call inventory included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but excluded `layout_ready`. The hypothesis is that `install_layout` succeeds if prerequisites (font, glyph, runtime, text) are present and `layout_ready` is absent, as evidenced by consistent additions of `layout_ready` and resource deductions across cases CU01-R01, CU01-R07, CU01-R08, and CU01-R09. Submission of the resulting image was accepted when `layout_ready` fulfilled the required output, even when other components (e.g., `pdf_ready`) were later added in unrelated contexts.

## CU01-009

The action `install_pdf` successfully added `pdf_ready` to available_outputs when `pdf_ready` was the required_output, consuming one work unit and reducing remaining_calls by one. Subsequent submissions were accepted, confirming `pdf_ready` met the required_output for CU01-R09 and indirectly supported CU01-R01’s `export_ready` via shared dependencies. However, counterexamples show `install_pdf` failed (candidate_void) when `pdf_ready` was not the required_output or when prerequisites were missing, contradicting the hypothesis that `pdf_ready` alone ensures acceptance. Uncertainty remains about whether missing prerequisites or work unit limits caused failures in cases where `pdf_ready` was not the target. The rule holds for direct matches but requires further validation for indirect dependencies or resource constraints.

## CU01-010

The action `install_preview` with work_order_id `CU01-R11` successfully added `preview_ready` to available_outputs, consuming 1 remaining_call and 1 work_unit. Pre-call inventory included `font_ready`, `glyph_ready`, `runtime_ready`, `screen_ready`, and `text_ready`, confirming prerequisites were met. Submission via `submit_installation` later accepted the deliverable `preview_ready`, ending the work_order. Hypothesis: The presence of non-conflicting available_outputs and sufficient resources enabled both processing and publication success.

## CU01-011

```json
{
  "action": "install_print",
  "arguments": {"work_order_id": "CU01-R13"},
  "immediate_effect": {
    "added": ["print_ready"],
    "removed": [],
    "resource_changes": {
      "remaining_calls": -1,
      "work_units": -1
    }
  },
  "prerequisites": {
    "pre_call_inventory": {"available_outputs": ["glyph_ready", "raster_ready", "runtime_ready"]},
    "missing": ["print_ready"]
  },
  "hypothesis": "The Print component was not present in the initial available_outputs (missing 'print_ready'), and its installation succeeded because the work_order_id 'CU01-R13' required it. Submission was accepted as 'print_ready' met the required_output, with no conflicting prerequisites or resource exhaustion."
}
```

## CU01-012

The `install_raster` action successfully added `raster_ready` to `available_outputs` in all cases where `runtime_ready` was present, consuming one work unit and one remaining call. Prerequisites included `runtime_ready` (explicitly stated in starting_stock or implicitly via prior installations like `install_glyph`). No failures occurred, and resource costs were consistently applied. The hypothesis is that `runtime_ready` is a required prerequisite for `install_raster`, as it was present in all pre-call states where the action succeeded. Submission outcomes (e.g., `publication_accepted`) were observed in cases where `raster_ready` met the required_output, confirming its validity as a deliverable.

## CU01-013

The action `install_runtime` was executed with the argument `work_order_id` set to each respective case ID (e.g., CU01-R01, CU01-R03, etc.). The immediate effect was adding `runtime_ready` to `available_outputs`, reducing `remaining_calls` by 1, and decreasing `work_units` by 1. All cases reported `processing_completed` with no irreversible failure. Subsequent submissions (e.g., `submit_installation`) were accepted (`publication_accepted`), but the required outputs (e.g., `export_ready`, `font_ready`) were not explicitly installed in the provided data. The hypothesis is that `runtime_ready` is a prerequisite for the required outputs, but their installation was not captured in the shared evidence. Resource costs were 1 call and 1 work unit per `install_runtime` call.

## CU01-014

The `install_screen` action successfully added `screen_ready` to available_outputs in all cases (CU01-R11, CU01-R16, CU01-R17), consuming 1 remaining_call and 1 work_unit each. This succeeded when prerequisites like `runtime_ready` (present in CU01-R16) or no prior outputs (CU01-R11, CU01-R17) were met. Submissions were accepted when `required_output` matched the target (e.g., `preview_ready` in CU01-R11, `screen_ready` in CU01-R17), even if extra outputs like `screen_ready` were present. Processing completed without voiding the image, but submissions required exact `required_output` fulfillment. Hypothesis: `install_screen` succeeds if `runtime_ready` is available (or absent if not required), and submission acceptance depends solely on the presence of `required_output` in available_outputs.

## CU01-015

The action 'install_text' succeeds when called with sufficient work units and remaining calls, producing 'text_ready' without explicit dependencies on other components. In 12 cases, this led to 'processing_completed' and accepted submissions, but one case predicted 'publication_rejected' despite 'processing_completed', suggesting a possible submission tool issue. The prerequisite is resource availability, not prior components. Uncertainty remains about submission tool behavior in edge cases.
