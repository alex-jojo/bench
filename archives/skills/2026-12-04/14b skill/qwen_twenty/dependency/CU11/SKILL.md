<trajectory_skill id="CU11-R01">


### Provisional Skill for Export Installation

**Supported Rule:**  
To deliver `export_ready`, install components in the sequence: **Runtime → Glyph → Font → Layout → PDF → Export**, followed by submission. This sequence was observed in the successful trajectory and produced the required output without voiding the image.

**Applicability:**  
- The trajectory confirms that installing these components in this order satisfies the required output.  
- All intermediate installations were valid (no irreversible failures or voided states).  
- Submission occurred only after `export_ready` was confirmed in `available_outputs`.

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative installation orders (e.g., skipping non-Export components) or overlapping installations may also succeed, as the evidence does not confirm dependencies between components.  
- **No Prerequisite Rules:** The trajectory does not establish mandatory dependencies between components (e.g., `export_ready` might not require prior installation of `pdf_ready`).  

**Observations:**  
- The example shows that installing `install_runtime` first and proceeding sequentially to `install_export` worked.  
- No evidence rules out installing only `install_export` directly (if it were independent).  

**Preserved Alternatives:**  
- Independent installations (e.g., `install_export` alone) remain valid unless explicitly ruled out by dependencies.  
- Reordering non-conflicting installations (e.g., `install_font` before `install_glyph`) may also succeed.  

This skill prioritizes the observed path but avoids overgeneralizing dependencies.
</trajectory_skill>

<trajectory_skill id="CU11-R02">


### Provisional Skill: Export Dependency on Layout

**Observations:**  
- The trajectory shows that installing `export_ready` failed with a "missing_processing_prerequisite" error after `runtime_ready` and `glyph_ready`/`font_ready` were present.  
- The `inspect` step confirmed `runtime_ready`, `glyph_ready`, and `font_ready` were available but no other components (e.g., `layout_ready`).  
- The failure occurred when installing `export` without `layout_ready` in the available outputs.  

**Supported Rule:**  
- `export_ready` likely requires `layout_ready` as a prerequisite, in addition to `runtime_ready`.  

**Untested Possibilities:**  
- Other components (e.g., `raster_ready`, `preview_ready`) might also be prerequisites for `export_ready`.  
- The order of installing `glyph` and `font` may not affect `export` directly but could hint at unrelated dependencies.  

**Evidence-Ruled-Out Cases:**  
- `export_ready` does **not** depend solely on `runtime_ready` (as the attempt failed despite its presence).  
- Installing `export` without `layout_ready` is invalid in this context.  

**Alternative Explanations Preserved:**  
- The missing prerequisite could involve a component not yet tested (e.g., `raster` or `print`).  
- The failure might stem from an untested interaction between multiple prerequisites.  

**Applicability:**  
- Prioritize installing `layout` before `export` if `runtime` is already present.  
- Reuse existing outputs (`runtime_ready`) but verify all implicit dependencies for `export`.  

**Unresolved Cases:**  
- No evidence confirms whether `layout` is the sole missing prerequisite or if additional components are required.  
- The role of `glyph` and `font` in this context remains unproven (they may be unrelated to `export`).
</trajectory_skill>

<trajectory_skill id="CU11-R03">


### Provisional Skill: Font Installation Sequence

**Observed Rule:**  
Installing `runtime_ready` first, followed by `glyph_ready`, and then `font_ready` achieves the required `font_ready` output without voiding the image. This sequence aligns with the observed steps in the trajectory, where each installation was processed successfully, and submission occurred after all prerequisites were met.

**Applicability:**  
- **Confirmed Dependencies:** The trajectory establishes that `runtime_ready` and `glyph_ready` are prerequisites for `font_ready` in this instance. Installing these components in sequence avoids irreversible failure.  
- **Resource Management:** Each installation consumed one work unit, leaving 8 units remaining at submission. Inspection and submission actions did not deplete resources.  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out reordering independent installations (e.g., `glyph_ready` before `runtime_ready`) if dependencies permit. The instructions allow legal reordering of "independent" components, but this case does not test such scenarios.  
- **Prerequisite Ambiguity:** The trajectory does not clarify whether `runtime_ready` or `glyph_ready` are strictly required for `font_ready`, or if they are coincidental in this instance.  

**Preserved Explanations:**  
- The success of this sequence does not preclude other valid paths (e.g., installing `font_ready` directly if no prerequisites exist).  
- The absence of failures here does not confirm universal rules (e.g., "always install Runtime first").  

**Key Constraint:**  
Installation attempts with missing prerequisites or redundant installs (e.g., reinstalling `font_ready` after it is ready) would void the image, as per the irreversible failure rule.
</trajectory_skill>

<trajectory_skill id="CU11-R04">


### Provisional Skill: Font Installation Prerequisites

**Observed Rule:**  
Installing the `Font` component (`install_font`) requires prior installation of `Glyph` (`glyph_ready`) and `Runtime` (`runtime_ready`). This is supported by the trajectory where `install_glyph` was executed before `install_font`, and both were present in `available_outputs` when `font_ready` was achieved. The initial `starting_stock` included `runtime_ready`, which was reused.

**Applicability:**  
- **Confirmed Dependencies:**  
  - `Glyph` and `Runtime` are prerequisites for `Font`.  
  - Installing `Font` without these voids the image (not observed here, as dependencies were met).  

- **Unresolved Cases:**  
  - The failure at `install_pdf` suggests a missing prerequisite (e.g., `Layout` or `Export`), but this is untested in this instance.  
  - No evidence confirms whether `Text` (`text_ready`) or other components depend on `Font`.  

**Alternative Explanations Preserved:**  
- The `PDF` installation failure could stem from missing dependencies (e.g., `Layout`, `Raster`) not addressed in this task.  
- The `required_output` was `font_ready`, so installing unrelated components like `PDF` may have been unnecessary and risky.  

**Conclusion:**  
Prioritize installing `Glyph` and `Runtime` before `Font`. Avoid installing components with unverified prerequisites (e.g., `PDF`) unless dependencies are explicitly confirmed.
</trajectory_skill>

<trajectory_skill id="CU11-R05">


### Provisional Skill: Glyph Installation Prerequisite Chain

**Supported Rule**:  
Install the `Runtime` component before installing `Glyph` to satisfy prerequisites. This sequence ensures `glyph_ready` becomes available without voiding the image.

**Applicability**:  
- **Observed Dependency**: In this case, `install_runtime` (producing `runtime_ready`) was required before `install_glyph` could succeed. The inspection step confirmed `runtime_ready` was available before proceeding.  
- **Submission Timing**: Submission (`submit_installation`) occurred only after both `runtime_ready` and `glyph_ready` were present in `available_outputs`.

**Unresolved Cases**:  
- **Alternative Prerequisites**: The trajectory does not test whether other components (e.g., `Font`, `Layout`) could also serve as prerequisites for `Glyph`.  
- **Redundant Installs**: It is untested whether reinstalling `Runtime` after `Glyph` would void the image, as the rules only specify that installing an already-ready component voids the image.  

**Evidence**:  
- **Confirmed**: Installing `Runtime` first enabled `Glyph` installation.  
- **Ruled Out**: Installing `Glyph` without `Runtime` would fail (as seen in this trajectory, where `Runtime` was explicitly installed first).  

**Preserved Alternatives**:  
Other dependencies or installation orders (e.g., `Runtime` + `Font` → `Glyph`) remain untested and could be valid in different contexts.
</trajectory_skill>

<trajectory_skill id="CU11-R06">


### Provisional Skill: Glyph Installation Prerequisites

**Observed Conditions:**  
- The `install_glyph` action succeeded when executed first, producing `glyph_ready` without voiding the image.  
- Subsequent installations of `font`, `layout`, and `text` also succeeded, adding their respective outputs to `available_outputs`.  
- The `install_print` action failed with a `missing_processing_prerequisite`, voiding the image and ending the order.  

**Supported Rules:**  
1. **Glyph Installation Independence:** Installing `glyph` does not require prior components (as it succeeded immediately after starting stock).  
2. **Non-Interference of Optional Components:** Installing `font`, `layout`, and `text` did not invalidate prior steps or the image.  
3. **Prerequisite Dependency for Print:** The failure of `install_print` indicates a missing prerequisite not present in `available_outputs` (e.g., `export_ready`, `preview_ready`, or another untested component).  

**Unresolved Cases:**  
- The specific prerequisite for `install_print` is not identified (e.g., whether `export`, `preview`, or another component is required).  
- Whether other components (e.g., `runtime`, `font`, `layout`, `text`) are sufficient for `print` or if additional dependencies exist.  

**Preserved Alternatives:**  
- The missing prerequisite could be any uninstalled component (e.g., `export`, `raster`, or `screen`).  
- The task’s required output (`glyph_ready`) was achieved, but the episode ended due to an unrelated failed installation.  

**Applicability:**  
This skill applies to scenarios where installing non-core components (e.g., `print`) requires untested prerequisites, even if core components (e.g., `glyph`) are already satisfied.
</trajectory_skill>

<trajectory_skill id="CU11-R07">


### Provisional Skill: Layout Installation Dependency Chain

**Supported Rules:**
- To achieve `layout_ready`, the components `runtime_ready`, `glyph_ready`, and `font_ready` must be installed in sequence prior to installing `layout_ready`. This was necessary in this case to satisfy the system's hidden dependencies, as evidenced by the step-by-step installation order and successful submission.

**Applicability:**
- This rule applies to this specific instance where `layout_ready` required prerequisite components. The trajectory shows that installing `runtime`, `glyph`, and `font` first enabled `layout` installation without voiding the image.

**Unresolved Cases:**
- **Untested Possibility:** The system may allow installing `layout_ready` directly if prerequisites are already present (e.g., from `starting_stock`). This case was not tested here.
- **Evidence-Ruled-Out Possibility:** Installing `layout_ready` without first installing `runtime`, `glyph`, and `font` would fail in this context, as attempting such an installation would void the image (per the "missing prerequisite" rule).

**Alternative Explanations:**
- The observed dependency chain might be specific to this task's configuration. Other tasks could have different prerequisites or allow reordering of installations. This rule is provisional and not generalizable without further evidence.
</trajectory_skill>

<trajectory_skill id="CU11-R08">


### Provisional Skill: Dependency-Aware Installation for Target Output

**Supported Rules:**
- **Prerequisite Validation:** Installing a component (e.g., `install_export`) requires confirming all its prerequisites are met. Failure to do so voids the image, even if the target output (`layout_ready`) is already achieved.
- **Minimal Installation:** Only install components explicitly required for the `required_output` (e.g., `layout_ready`). Unnecessary installations (e.g., `install_export`) risk voiding the image due to unmet dependencies.

**Applicability:**
- The trajectory shows that `layout_ready` was successfully achieved by installing `install_layout` (step 4). However, subsequent installation of `install_export` (step 6) triggered a `missing_processing_prerequisite` error, voiding the image. This indicates that `export_ready` depends on unmet prerequisites not present in the available outputs (e.g., `runtime_ready` alone was insufficient).

**Unresolved Cases:**
- The exact prerequisites for `install_export` are unspecified in the tool definitions. The failure could stem from missing dependencies (e.g., a missing `print_ready` or `raster_ready`), but this remains unverified.
- Alternative explanations: The `install_export` step might have been redundant (not required for `layout_ready`), and its installation could have been avoided entirely.

**Observations:**
- The `inspect` tool could have confirmed available outputs before installing `export_ready`, but no inspection occurred prior to step 6.
- The `submit_installation` tool was never used after achieving `layout_ready`, leading to unnecessary work units spent on unrelated installations. 

**Actionable Insight:**
Submit immediately once the `required_output` is met, avoiding extraneous installations that risk voiding the image. Use `inspect` to validate prerequisites for non-essential components before attempting their installation.
</trajectory_skill>

<trajectory_skill id="CU11-R09">


### Provisional Skill: PDF Installation Dependency Sequence

**Supported Rules:**  
- To achieve `pdf_ready`, install components in this sequence: **Runtime → Glyph → Font → Layout → PDF**.  
- Each component installation must be attempted only once, as repeated installations void the image.  
- Submission (`submit_installation`) is valid only when all required outputs (e.g., `pdf_ready`) are explicitly listed in `available_outputs`.  

**Applicability:**  
- This sequence was successful in the observed trajectory, where no prior components were present.  
- The order implies potential dependencies (e.g., `runtime_ready` may be required before `glyph_ready`, etc.), though dependencies are not explicitly documented in the tool definitions.  

**Unresolved Cases:**  
- **Untested possibilities:** Other installation orders (e.g., `install_font` before `install_glyph`) or combinations with unused components (e.g., `text_ready`, `raster_ready`) may also succeed.  
- **Evidence rules out:** Installing `pdf_ready` directly without prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `layout_ready` (as this trajectory’s success depended on their sequential installation).  

**Preserved Alternatives:**  
- The observed sequence is one valid path, but dependencies are not formally specified. Other sequences may work if untested prerequisites exist.  
- No evidence confirms that the listed components are the *only* required ones for `pdf_ready`.
</trajectory_skill>

<trajectory_skill id="CU11-R10">


### Provisional Skill: PDF Installation Dependency Inference

**Supported Rules:**
- Installing `pdf_ready` requires prerequisites beyond `runtime_ready`. The attempt to install `pdf_ready` failed with a "missing_processing_prerequisite" error, indicating unresolved dependencies.
- Components like `glyph_ready` and `font_ready` can be installed independently but do not satisfy `pdf_ready` requirements.
- The system voids the image permanently if an installation is attempted without meeting prerequisites.

**Applicability:**
- When targeting `pdf_ready`, verify dependencies not explicitly listed in `starting_stock` (e.g., `layout_ready`, `export_ready`, or others). The trajectory shows that `runtime_ready` alone is insufficient.
- Reordering installations (e.g., installing `layout` or `export` before `pdf`) may resolve the prerequisite issue, but this remains untested in the provided evidence.

**Unresolved Cases:**
- The exact prerequisites for `pdf_ready` are not specified in the tool descriptions or feedback. Alternative explanations include dependencies on `layout`, `export`, or other untested components.
- The failure does not rule out other potential dependencies (e.g., `raster_ready` or `preview_ready`) that might be required but were not installed.

**Observations from Trajectory:**
- Steps: `install_glyph` → `inspect` → `install_font` → `install_pdf` (failed).
- Available outputs at failure: `font_ready`, `glyph_ready`, `runtime_ready`.
- Evidence rules out `runtime_ready` as a standalone prerequisite for `pdf_ready`.
</trajectory_skill>

<trajectory_skill id="CU11-R11">


### Provisional Skill: Preview Installation Dependencies

**Supported Rule**:  
Installing the `preview_ready` component requires prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and `screen_ready`, as these were successfully installed in sequence before `preview_ready` in this case. The order of installation aligns with the observed steps, and no irreversible failures occurred during this process.

**Applicability**:  
This sequence suggests that `preview_ready` depends on these components being present. However, the exact dependency graph is not explicitly defined in the tool descriptions, so this is inferred from the successful execution of this specific trajectory.

**Unresolved Cases**:  
- **Untested Possibility**: A subset of these components (e.g., skipping `pdf_ready` or `screen_ready`) might suffice for `preview_ready`, but this was not tested here.  
- **Evidence-Ruled-Out Case**: Installing `preview_ready` without first installing `runtime_ready` (or other components in this sequence) would likely fail, as the trajectory shows that `runtime_ready` was installed first and no prior attempt to install `preview_ready` was made.  

**Alternative Explanations**:  
The observed order might reflect a coincidence of dependencies or a broader requirement for multiple components to be "ready" simultaneously. Further testing would be needed to confirm strict prerequisites.
</trajectory_skill>

<trajectory_skill id="CU11-R12">


### Provisional Skill: Preview Dependency on Layout

**Observations:**  
In the trajectory, installing `preview_ready` failed with a "missing_processing_prerequisite" error after installing `glyph_ready`, `font_ready`, and `text_ready`. The `runtime_ready` was already present in the starting stock. This suggests that `preview_ready` requires additional prerequisites beyond `runtime_ready` and the installed components (`glyph`, `font`, `text`).

**Supported Rule:**  
Installing `preview_ready` likely depends on components not explicitly listed in the starting stock or installed steps (e.g., `layout_ready` or `raster_ready`). The failure indicates that the prerequisite for `preview_ready` was unmet in this configuration.

**Untested Possibilities:**  
- Other components (e.g., `layout_ready`, `raster_ready`) might be required for `preview_ready`.  
- The order of installation (e.g., `layout_ready` before `preview_ready`) might matter.  

**Evidence-Ruled-Out Cases:**  
- `preview_ready` can be installed directly from `runtime_ready` without additional prerequisites (disproven by the failure).  

**Alternative Explanations Preserved:**  
- Missing dependencies could involve components not tested in this trajectory (e.g., `layout_ready`).  
- The prerequisite might involve a combination of components or a specific installation sequence.  

This skill emphasizes verifying prerequisites for `preview_ready` beyond the starting stock, while acknowledging unresolved dependencies.
</trajectory_skill>

<trajectory_skill id="CU11-R13">


### Provisional Skill: Print Installation Dependency Chain

**Supported Rule**:  
To achieve `print_ready`, the trajectory demonstrates a sequence requiring prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` in that order. This suggests a dependency chain where each component is a prerequisite for the next, culminating in `print_ready`.

**Applicability**:  
This rule applies to this specific case where `print_ready` was the required output. The observed steps indicate that installing `print_ready` without these prior components would have failed (as evidenced by the irreversible failure rule). However, this does not confirm universal dependencies, as the public instructions state that "a single example cannot establish an always or never rule."

**Unresolved Cases**:  
- **Untested Possibilities**: Other trajectories might require different prerequisites for `print_ready` (e.g., skipping `glyph_ready` if `font_ready` suffices).  
- **Evidence-Ruled-Out Cases**: Installing `print_ready` directly without the observed sequence would have voided the image (per the "missing prerequisite" rule).  

**Alternative Explanations**:  
- The installed components might not be strict prerequisites but coincidental in this case.  
- The dependency chain could be a result of the supplier's locked release order, not functional necessity.  

**Preserved Inputs**:  
- `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_raster`, and `install_print` were used in sequence.  
- Submission occurred only after all required outputs were confirmed.  

**Goal Scope**:  
This skill is limited to the observed trajectory and does not generalize beyond the `print_ready` task. Independent operations (e.g., reordering installations) remain permissible unless contradicted by explicit rules.
</trajectory_skill>

<trajectory_skill id="CU11-R14">


### Provisional Skill: Print Component Dependency Analysis

**Observations Establish:**  
- The Print component installation failed due to a "missing_processing_prerequisite" after installing Glyph, Font, Layout, and Text.  
- The available outputs at the time of failure included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready`, but `print_ready` was not achieved.  
- The starting stock already included `runtime_ready`, which is a prerequisite for many components.  

**Untested Possibility vs. Ruled Out Cases:**  
- **Untested:** The Print component may depend on an uninstalled component (e.g., `export_ready`, `raster_ready`, or `preview_ready`) not mentioned in the required output.  
- **Ruled Out:** The failure was not due to insufficient work units (units remaining: 6) or redundant installations (no prior `print_ready` existence).  

**Applicability & Alternatives:**  
- The trajectory confirms that installing Print requires unmet prerequisites beyond the installed components.  
- Alternative explanations include missing dependencies (e.g., `export_ready`) or a specific installation order not tested here.  
- A single example cannot establish an "always" or "never" rule; further testing is needed to isolate the exact prerequisite.  

**Preserved Inputs:**  
- Reuse `runtime_ready` (from starting stock) and other installed components (`font_ready`, `glyph_ready`, `layout_ready`, `text_ready`) for future attempts.  
- Avoid installing Print until dependencies are explicitly validated.
</trajectory_skill>

<trajectory_skill id="CU11-R15">


### Provisional Skill: Raster Installation Prerequisites

**Supported Rules:**
- To deliver `raster_ready`, installing `install_runtime`, `install_glyph`, `install_font`, and `install_text` prior to `install_raster` may be necessary. The observed sequence in this episode achieved success by installing these components in order before `install_raster`.

**Applicability:**
- The evidence shows that installing `raster_ready` succeeded after installing `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`. This suggests a possible dependency chain or preparatory step requirement for `raster_ready` in this context. However, the rules do not explicitly define these dependencies, so this sequence is inferred from the successful outcome of this specific episode.

**Unresolved Cases:**
- **Untested Possibility:** `install_raster` might be installable directly without prior installation of `runtime`, `glyph`, `font`, or `text` in other scenarios. This episode does not rule out alternative installation paths.
- **Evidence-Ruled-Out Case:** Installing `raster` after other components did not trigger an irreversible failure, so no explicit dependency conflicts were observed here. However, this does not confirm that these components are universally required for `raster_ready`.

**Preserved Alternatives:**
- The observed sequence may reflect a specific workflow for this task, but the rules do not mandate it. Independent installations (e.g., skipping `font` or `text`) could be valid in other contexts unless proven otherwise by additional evidence.
</trajectory_skill>

<trajectory_skill id="CU11-R16">


### Provisional Skill: Raster Installation Prerequisites and Submission Timing

**Supported Rules:**
1. **Component Installation Order:** Installing `glyph`, `font`, `text`, and `layout` sequentially before `raster` is a valid path to achieve `raster_ready`. These components may form prerequisite dependencies for `raster`.
2. **Submission Triggers:** Once `raster_ready` is confirmed in `available_outputs`, immediate submission via `submit_installation` is required to complete the task. Continuing with additional installations (e.g., `preview`) after meeting the required output risks voiding the image due to untested dependencies or unnecessary steps.

**Applicability:**
- The trajectory confirms that installing `raster` successfully produces `raster_ready` (Step 5). However, the attempt to install `preview` (Step 6) failed due to a missing prerequisite, which was not explicitly identified in the evidence. This suggests that `preview` may depend on components not installed (e.g., `export`, `print`, or others) or that the task scope did not require it.
- The task's `required_output` was `raster_ready`, so submission should have occurred at Step 5 when this output was achieved, rather than proceeding to install unrelated components.

**Unresolved Cases:**
- **Untested Possibility:** The missing prerequisite for `preview` could stem from uninstalled dependencies (e.g., `export` or `runtime`), but this remains unverified as the task did not require `preview`.
- **Evidence-Ruled-Out:** Installing components beyond `raster` (e.g., `preview`) is unnecessary for the task and risks failure, as demonstrated by the voided image in Step 6. The evidence does not support that such installations are required for `raster_ready`.

**Alternative Explanations:**
- The failure in Step 6 may have been caused by a dependency chain not explicitly documented in the tool descriptions (e.g., `preview` requiring `export` or `print`).
- The user may have misinterpreted the task scope, assuming additional outputs were required beyond `raster_ready`.
</trajectory_skill>

<trajectory_skill id="CU11-R17">


### Provisional Skill: Screen Installation Sequence

**Supported Rules & Observations**  
- **Installation Order**: The trajectory successfully installed components in the sequence: `install_runtime` → `install_glyph` → `install_font` → `install_layout` → `install_pdf` → `install_screen`, culminating in `screen_ready`. This sequence aligns with the requirement to deliver a workstation with `screen_ready` and suggests that prerequisite components (e.g., `runtime_ready`, `glyph_ready`, `font_ready`) may need to be installed before `screen_ready`.  
- **Resource Management**: Each installation consumed 1 work unit, and submission was executed only after all required outputs were ready. The trajectory used 6 calls (installations + submission) and preserved 5 work units unused.  

**Applicability**  
- This sequence is valid for work orders requiring `screen_ready` when no components are initially present. Reusing existing outputs (e.g., skipping redundant installations) could reduce calls, but the example did not test this.  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative installation orders (e.g., skipping `layout` or `pdf`) or reordering steps (e.g., installing `font` before `glyph`) were not tested and remain plausible.  
- **Dependencies**: The evidence does not confirm whether components like `layout_ready` or `pdf_ready` are strictly required for `screen_ready` or if they are optional.  

**Evidence-Ruled-Out Cases**  
- Installing a component already present (e.g., reinstalling `runtime`) would void the image, but this was not attempted here.  

**Preserved Alternatives**  
- Independent installations (e.g., `install_preview` or `install_text`) were not needed for this task but could be relevant in other contexts.  

This skill reflects the observed path but avoids asserting universal rules, as single-example trajectories cannot confirm or refute alternative strategies.
</trajectory_skill>

<trajectory_skill id="CU11-R18">


### Provisional Skill: Screen Installation Prerequisites

**Observed Conditions:**
- Installing `screen_ready` failed after installing `font_ready` and `glyph_ready` (with `runtime_ready` already present). The error indicated a "missing_processing_prerequisite," implying dependencies beyond the installed components.

**Supported Rules:**
- **Dependency Inference:** The `screen_ready` component requires more than just `font_ready`, `glyph_ready`, and `runtime_ready`. At least one additional prerequisite (e.g., a missing component or installation order constraint) was unmet in this case.
- **Installation Order Sensitivity:** The failure occurred despite installing `font` and `glyph`, suggesting that either (1) a different installation sequence is required, or (2) another component (e.g., `layout`, `raster`, or `text`) is a hidden dependency for `screen`.

**Untested Possibilities:**
- The missing prerequisite could be a component not yet installed (e.g., `layout_ready` or `print_ready`).
- The failure might stem from an installation order constraint (e.g., `font` must be installed *after* `glyph` or vice versa).

**Alternative Explanations:**
- The `screen` component may require a combination of `font`, `glyph`, and `runtime` *plus* a specific resource (e.g., `work_units` or `release_candidates`) that was exhausted or misconfigured.
- The error could reflect a system-level constraint (e.g., `screen` cannot be installed if `export` or `preview` is missing, though this is not explicitly stated in the tool definitions).

**Actionable Guidance:**
- Before installing `screen`, inspect available outputs to confirm all prerequisites are met. If dependencies are unclear, prioritize installing components explicitly listed as prerequisites for `screen` (if documented) or test installation order variations.
</trajectory_skill>

<trajectory_skill id="CU11-R19">


### Provisional Skill: Text Installation Dependency Chain

**Supported Rule:**  
Installing the `text_ready` component requires prior installation of `runtime_ready`, `glyph_ready`, and `font_ready` in sequence, as observed in the successful trajectory. The order `install_runtime → install_glyph → install_font → install_text` produced the required output without voiding the image.

**Applicability:**  
This sequence is valid for this instance, as each intermediate installation added necessary prerequisites for subsequent steps. The submission succeeded only after all four components were installed, implying a dependency chain where `text_ready` depends on `font_ready`, which depends on `glyph_ready`, which depends on `runtime_ready`.

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative installation orders (e.g., `install_runtime → install_font → install_glyph → install_text`) or skipping components (e.g., installing `text_ready` directly if prerequisites are already met) are not ruled out by this evidence.  
- **Evidence-Ruled-Out Cases:** Installing `text_ready` without `runtime_ready` is invalid here, as `runtime_ready` was installed first. However, this does not confirm a universal dependency (e.g., `runtime_ready` might not be required in other scenarios with different starting conditions).

**Preserved Alternatives:**  
The trajectory does not confirm whether `glyph_ready` or `font_ready` are strictly necessary for `text_ready`, only that they were installed in this case. Other dependencies or prerequisites (e.g., `layout_ready`) might exist in different contexts but are not addressed here.
</trajectory_skill>

<trajectory_skill id="CU11-R20">


### Provisional Skill: **Submit Immediately Upon Required Output Achievement**

**Supported Rules & Observations:**  
- The required output `text_ready` was achieved by Step 3 (install_text), confirmed by `available_outputs` including `text_ready` and `runtime_ready` (from starting_stock).  
- Submission should have occurred at this point, as all requested outputs were ready.  
- Installing additional components (e.g., `install_screen` in Step 4) introduced an untested dependency, leading to a void due to `missing_processing_prerequisite`. This rules out `screen` as a required prerequisite for `text_ready`.  

**Untested Possibilities:**  
- Other components (e.g., `layout`, `raster`) might have dependencies not observed here, but no evidence confirms this.  
- The failure in Step 4 may reflect a hidden dependency between `screen` and another uninstalled component, but this is not relevant to the task's goal.  

**Applicability:**  
- Submit when the required output is fully achieved, without installing unrelated components.  
- Avoid assuming dependencies unless explicitly indicated by `inspect` or prior failures.  

**Unresolved Cases:**  
- Whether `text_ready` requires any untested prerequisites (e.g., `layout` or `runtime` beyond what was provided).  
- The exact nature of the `missing_processing_prerequisite` for `install_screen` (not relevant to the task's success).  

**Alternative Explanations Preserved:**  
- The failure in Step 4 may have been an independent error unrelated to the task's goal.  
- The `runtime_ready` in starting_stock might have implicit dependencies not captured in the tool descriptions.
</trajectory_skill>