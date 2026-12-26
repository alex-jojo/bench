# L1 Skill Library

## CU05-001

The installation of the Export component failed due to a missing prerequisite, as the required output 'export_ready' was not present in the initial available_outputs. The action 'install_export' triggered a 'candidate_void' status, ending the work order. Pre-call inventory included 'runtime_ready' but lacked 'export_ready', which is necessary for the installation. This aligns with the feedback indicating 'missing_processing_prerequisite' as the reason for failure. The operation consumed one work unit and reduced remaining calls by one, but no outputs were added or removed besides the void status. The hypothesis is that the absence of 'export_ready' in the initial state directly caused the candidate_void outcome, as the Export component's installation requires it to be absent and unlocked, which was not the case here.

## CU05-002

The failure of `install_pdf` in CU05-R04 and CU05-R10 occurred when the required output (`font_ready` or `pdf_ready`) was absent from `available_outputs` before the call, triggering `candidate_void`. The hypothesis that installing misaligned components (e.g., `pdf_ready` when `font_ready` was needed) or missing prerequisites (e.g., `font_ready` in CU05-R10) causes failure is supported. However, the counterexample in cross_feedback shows `install_pdf` succeeded when `pdf_ready` aligned with the required output (`pdf_ready`), contradicting the claim that misalignment alone triggers failure. The critical prerequisite is the presence of the required output in `available_outputs` before installation. Uncertainty remains about whether other dependencies beyond the required output are necessary, as the examples do not clarify this. The revised rule: installation fails if the required output is not present in `available_outputs` at the time of the call.

## CU05-003

The install_preview action failed due to **missing_processing_prerequisite**, confirmed by **candidate_void** outcomes. In three cases, *preview_ready* was absent from *available_outputs*, and *required_output* (e.g., *glyph_ready*, *layout_ready*) was unrelated to *preview_ready*, aligning with the rule that installing components unrelated to *required_output* is invalid. However, the third case (CU05-R12) showed a mismatch (*prediction: null* vs. *expected: candidate_void*), indicating uncertainty in detecting prerequisite failures when *preview_ready* is not explicitly required. Failures stemmed from misalignment with *required_output* or unrecorded dependencies, with resource costs decremented but no direct dependency on *preview_ready* in the *required_output*. Uncertainty persists in detecting prerequisites when *preview_ready* is not explicitly tied to the task.

## CU05-004

The action `install_screen` was attempted in two cases (CU05-R18 and CU05-R20) but resulted in `candidate_void` due to missing prerequisites. In both, the required output (`screen_ready` for CU05-R18, `text_ready` for CU05-R20) was absent from the pre-call `available_outputs`, which included only `font_ready`, `glyph_ready`, and `runtime_ready` (with `text_ready` present in CU05-R20). The installation failed because the target output was not in the available inventory, and the operation was irreversible. Resource costs included a `-1` work unit and `-1` remaining call. The hypothesis is: **If the required output is not present in available_outputs before the install action, the operation will void the candidate.**

## CU05-005

```markdown
**Action:** `install_export` with `work_order_id` "CU05-R01".
**Prerequisites:** Initial inventory lacked `export_ready`; other components (`font_ready`, `glyph_ready`, etc.) were present.
**Immediate Effect:** Added `export_ready` to `available_outputs`, reduced `remaining_calls` (7 → 6) and `work_units` (5 → 4). Submission via `submit_installation` succeeded as `export_ready` fulfilled the `required_output`.
**Resource Costs:** 1 call, 1 work unit consumed.
**Hypothesis:** Installing `export_ready` when absent enables submission, confirmed by the observed `publication_accepted` status.
```

## CU05-006

The action `install_font` with argument `work_order_id` was executed, adding `font_ready` to available outputs. Immediate effect: `operation_status` set to `processing_completed`, with `font_ready` added, and resource costs reduced by 1 call and 1 work unit. Pre-call inventory included `glyph_ready` and `runtime_ready` (from `starting_stock` or prior operations). Hypothesis: The presence of `glyph_ready` and `runtime_ready` (or their absence) did not block `install_font`, which succeeded due to valid prerequisites and available resources. Submission was not triggered here; `font_ready` would later be submitted if it matched `required_output`.

## CU05-007

The action `install_glyph` successfully adds `glyph_ready` to available outputs, consuming one remaining_call and one work_unit. Prerequisites include absence of `glyph_ready` and sufficient resources. Submissions after installation (e.g., `submit_installation`) yield `publication_accepted` when required_output (e.g., `export_ready`, `font_ready`) is met, though glyph installation itself does not directly fulfill these targets. Resource costs are consistent: remaining_calls and work_units decrement by 1. No irreversible failures observed; prior states with `runtime_ready` or other components do not block glyph installation.

## CU05-008

The `install_layout` action was executed with the prerequisite that the available outputs included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`. This was confirmed in all cases (e.g., CU05-R01, CU05-R07, CU05-R08, etc.), where these outputs were present before the call. The immediate effect added `layout_ready` to `available_outputs`, reduced `remaining_calls` by 1, and consumed 1 work unit. Resource costs were consistent across cases: `work_units` decreased by 1, and `remaining_calls` dropped by 1. No failures occurred, as the operation status was `processing_completed` in all instances. The hypothesis is that the presence of `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` in the pre-call inventory predicts the success of `install_layout`, as these prerequisites were shared across all cases where the action succeeded.

## CU05-009

The action `install_pdf` succeeds only when all prerequisites (`font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, `text_ready`) are present, as evidenced by consistent additions of `pdf_ready` and processing completion in two cases. Counterexamples confirm that missing any prerequisite (e.g., `layout_ready` or `text_ready`) causes `candidate_void`, invalidating the installation. The required_output `pdf_ready` depends directly on these components being available before the call. No other conditions are observed to influence success or failure, though unobserved cases (e.g., partial prerequisites) remain uncertain.

## CU05-010

The action `install_preview` succeeds only when `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, `screen_ready`, and `text_ready` are all present in the inventory, as missing `raster_ready` or `screen_ready` caused `candidate_void` in counterexamples. While `layout_ready` was absent in some cases without triggering voids, its role remains uncertain. The revised condition explicitly requires the listed components, with resource costs applied, but does not confirm additional dependencies. Uncertainty persists about whether other components (e.g., `layout_ready`) might also be prerequisites, as they were absent in some cases without failure.

## CU05-011

The action `install_print` was executed with work_order_id `CU05-R13`, adding `print_ready` to available_outputs. Pre-call inventory confirmed no prior `print_ready` but included `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, and `text_ready`. Resource costs: remaining_calls decreased by 1 (from 8 to 7), and work_units decreased by 1 (from 6 to 5). The operation status was `processing_completed`. Subsequent submission via `submit_installation` was accepted (`publication_accepted`), as `print_ready` fulfilled the required_output. Hypothesis: The successful installation relied on the absence of prior `print_ready` and sufficient work_units (initial 11, remaining 5 post-action). No prerequisites were violated, and the submission met the target of delivering the workstation with Print ready.

## CU05-012

Installing the Raster component adds `raster_ready` to available outputs, consuming one work unit and one remaining call. Prerequisites: `raster_ready` must not already be present, and sufficient resources (work_units ≥ 1, remaining_calls ≥ 1). Immediate effect: `raster_ready` is added; work_units and remaining_calls decrease by 1. All cases confirmed success when these conditions were met, with no prior `raster_ready` and available resources. Hypothesis: `install_raster` succeeds if `raster_ready` is absent and resources are sufficient, producing `raster_ready` without voiding the image.

## CU05-013

The action `install_runtime` adds `runtime_ready` to available outputs, consuming one call and one work unit. Across all cases, initial `available_outputs` were empty, and post-installation, `runtime_ready` was added. Subsequent submissions succeeded when `required_output` matched an available component (e.g., `export_ready`, `font_ready`, etc.), confirming that installing `runtime_ready` is a prerequisite for later submissions. The hypothesis: Installing `Runtime` when no other components are present adds `runtime_ready` and enables submission once the required output is fulfilled, as evidenced by consistent state changes and accepted submissions in all cases.

## CU05-014

The action `install_screen` succeeds only when all prerequisites (font_ready, glyph_ready, raster_ready, runtime_ready, text_ready) are present and `screen_ready` is absent. In the original cases, these prerequisites were met, leading to `screen_ready` addition, 1 work unit reduction, and success. Counterexamples show failures when prerequisites were incomplete (e.g., missing `raster_ready` or `text_ready`), causing `candidate_void` despite `screen_ready` being absent. The hypothesis must now specify that all five prerequisites are required, not just `screen_ready`'s absence. Resource changes (work_units, remaining_calls) remain consistent at -1 each on success, but failures may consume more resources. Uncertainty remains about whether partial prerequisites could suffice, but the evidence confirms full set necessity.

## CU05-015

The `install_text` action successfully adds `text_ready` to `available_outputs` when it is absent, consuming 1 work unit and 1 call. Prerequisites are the absence of `text_ready` in pre-call inventory and sufficient `work_units`. Immediate effects include `text_ready` addition, `work_units` and `remaining_calls` reduction by 1. Submissions succeed when `required_output` matches `text_ready`, yielding `publication_accepted`. The hypothesis holds across 14 consistent cases, with one uncertain instance where `prediction` was null. No counterexamples exist; all examples align with `install_text` succeeding under stated conditions, regardless of other components like `runtime_ready` being present.
