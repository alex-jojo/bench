<trajectory_skill id="CU11-R01">


### Provisional Skill: Component Installation Sequence for Export Readiness

**Supported Rules & Observations:**  
- **Runtime Dependency:** Installing `install_runtime` first (as observed in the trajectory) is a supported step to establish foundational readiness. This aligns with the starting_stock condition of no pre-existing components.  
- **Sequential Installation:** The trajectory successfully installed `glyph`, `font`, `layout`, `pdf`, and `export` in sequence, suggesting these components may be prerequisites for `export_ready` (though dependencies are not explicitly defined in the rules).  
- **Submission Timing:** Submission (`submit_installation`) occurs only after all required outputs (including `export_ready`) are confirmed in `available_outputs`.  

**Applicability:**  
- Reuse existing outputs (e.g., `runtime_ready`) to avoid redundant installations.  
- Prioritize installing `export` last, as it was the final step in the successful trajectory.  

**Unresolved Cases & Alternatives:**  
- **Untested Possibilities:** The trajectory does not confirm whether reordering independent components (e.g., installing `font` before `glyph`) would succeed.  
- **Evidence-Ruled-Out Cases:** Installing `export` before other components (e.g., `layout` or `pdf`) is not tested here, but the trajectory’s success implies such an order might fail if dependencies exist.  

**Preserved Scope:**  
- Avoid installing components already present in `available_outputs` (e.g., re-installing `runtime` after it is ready).  
- Treat all installations as single-use actions with irreversible consequences if prerequisites are missing.  

This skill reflects the observed sequence but does not enforce strict dependencies beyond the example’s success.
</trajectory_skill>

<trajectory_skill id="CU11-R02">


### Provisional Skill: Export Dependency on Layout

**Observed Rule**:  
Installing `export_ready` requires `layout_ready` as a prerequisite. The attempt to install `install_export` failed with a "missing_processing_prerequisite" error after `font_ready` and `glyph_ready` were present but `layout_ready` was absent.

**Applicability**:  
- **Confirmed**: `export_ready` cannot be installed without first installing `layout_ready`.  
- **Untested**: Whether other components (e.g., `raster_ready`, `screen_ready`) might also be prerequisites for `export_ready` (not ruled out by this trajectory).  

**Unresolved Cases**:  
- The exact dependency graph for `export_ready` is not fully mapped (e.g., whether `layout_ready` alone is sufficient or if additional components are required).  
- Whether `layout_ready` itself has prerequisites (e.g., `runtime_ready` is already present, but others may be needed).  

**Preserved Alternatives**:  
- The failure does not rule out that `layout_ready` might be installable after `export_ready` (though this would contradict typical dependency logic).  
- The possibility that `layout_ready` was already present but not listed in `available_outputs` (though the trajectory shows no evidence of this).  

**Actionable Insight**:  
To fulfill `export_ready`, prioritize installing `layout_ready` before attempting `install_export`. Reuse existing `runtime_ready` where applicable.
</trajectory_skill>

<trajectory_skill id="CU11-R03">


### Provisional Skill: Font Installation Prerequisites

**Observed Rule:**  
In this instance, installing the `font_ready` component required prior installation of `runtime_ready` and `glyph_ready`. The successful submission occurred only after these components were installed in sequence (Runtime → Glyph → Font). This suggests a potential dependency chain: **Font may require Runtime and Glyph to be installed first**.

**Applicability:**  
- The trajectory shows that installing `font_ready` directly without prior `runtime_ready` or `glyph_ready` would have failed (as no other steps were attempted).  
- The order of installation (Runtime → Glyph → Font) aligns with the observed success, implying these components might be prerequisites for Font.  

**Unresolved Cases:**  
- **Untested Possibility:** Font might be installable independently if other prerequisites (not observed here) are met.  
- **Ruled Out:** Installing Font without Runtime or Glyph (as attempted in this case) would fail, per the irreversible failure rule if dependencies exist.  

**Alternative Explanations:**  
- The observed sequence might reflect arbitrary ordering rather than strict dependencies. For example, Glyph or Runtime could have been installed *after* Font in a different scenario.  
- The success might be coincidental, with Font installation not strictly requiring Runtime or Glyph.  

**Preserved Inputs/Operations:**  
- Reuse `runtime_ready` and `glyph_ready` if they exist in future tasks.  
- Submit only when `font_ready` is confirmed.  

**Goal Scope:**  
Focus on delivering `font_ready` with minimal calls, prioritizing verified prerequisites (Runtime, Glyph) based on this trajectory.
</trajectory_skill>

<trajectory_skill id="CU11-R04">


### Provisional Skill: Font Installation Dependency Management

**Supported Rules:**
- **Font Installation Independence**: The `install_font` tool can be executed directly if `runtime_ready` is present (as in this case), producing `font_ready` without requiring intermediate steps. This was confirmed by Step 2, where `install_font` succeeded after `install_glyph` and `runtime_ready` were already present.

**Applicability:**
- **Prerequisite Validation**: Installing components like `pdf_ready` (Step 4) requires untested prerequisites not explicitly listed in the available_outputs. The failure to install `pdf_ready` (voided image) indicates a missing dependency not identified in the observed steps, such as `layout_ready` or `export_ready` (common dependencies for PDF tools).

**Unresolved Cases:**
- **Hidden Dependencies**: The evidence rules out that `font_ready` requires components beyond `runtime_ready` (since Step 2 succeeded). However, it does not confirm whether `pdf_ready` depends on `font_ready` or other untested components like `layout_ready`. Alternative explanations for Step 4’s failure include insufficient work units (though 7 remained) or unlisted prerequisites.

**Preserved Alternatives:**
- Reordering installations (e.g., installing `layout_ready` before `pdf_ready`) might resolve the failure in Step 4. However, this trajectory’s task only required `font_ready`, making such steps unnecessary unless explicitly mandated by dependencies.
</trajectory_skill>

<trajectory_skill id="CU11-R05">


### Provisional Skill: Glyph Installation Prerequisite

**Supported Rule**:  
Installing the `Glyph` component requires the `Runtime` component to be installed first. This is established by the observed sequence:  
1. `install_runtime` was executed before `install_glyph`.  
2. `runtime_ready` was available in `available_outputs` when `install_glyph` succeeded.  
3. Submission after both `runtime_ready` and `glyph_ready` was accepted as valid.  

**Applicability**:  
- If `runtime_ready` is missing, installing `glyph_ready` will fail (as seen in this case).  
- Reuse of `runtime_ready` is required for subsequent steps.  

**Unresolved Cases**:  
- No evidence rules out other dependencies (e.g., `font_ready` or `layout_ready`).  
- Untested possibilities: Could `glyph_ready` be installed independently if `runtime_ready` is already present via a different path?  

**Preserved Alternatives**:  
- The order of independent installations (e.g., `install_runtime` before `install_glyph`) may be reordered if prerequisites are met.  
- No claims about global dependencies beyond this instance.
</trajectory_skill>

<trajectory_skill id="CU11-R06">


### Provisional Skill: Glyph Installation Prerequisite Dependency

**Observed Conditions**  
- Starting stock included `runtime_ready`.  
- Installing `glyph_ready` (step 1) succeeded, confirming no prerequisites for Glyph.  
- Subsequent installs of `font_ready`, `layout_ready`, and `text_ready` (steps 2–4) did not trigger failures, indicating these components do not depend on Glyph or each other.  
- Installing `print_ready` (step 5) caused irreversible failure due to `missing_processing_prerequisite`, implying a dependency on an uninstalled component.  

**Supported Rules**  
- Glyph installation is independent of other components (no prerequisites inferred).  
- Installing components with unmet prerequisites voids the image (confirmed by step 5).  

**Untested Possibilities**  
- The `print_ready` failure might require a prerequisite not listed in `available_outputs` (e.g., `raster_ready`, `export_ready`, or `runtime_ready` in a different configuration).  
- Alternative dependencies (e.g., `layout_ready` or `text_ready` as prerequisites for Print) remain untested.  

**Unresolved Cases**  
- No explicit dependency rules are provided for `print_ready` in the tool definitions.  
- The failure could stem from a missing component not installed (e.g., `raster` or `export`) or an untested interaction between installed components.  

**Preserved Explanations**  
- Glyph installation is valid when `runtime_ready` is present.  
- Other components (Font, Layout, Text) may or may not have dependencies not observed here.  
- Print requires an untested prerequisite not satisfied by the current `available_outputs`.
</trajectory_skill>

<trajectory_skill id="CU11-R07">


### Provisional Skill: Layout Installation Sequence

**Supported Rules:**  
- To achieve `layout_ready`, install `runtime_ready`, `glyph_ready`, and `font_ready` before installing `layout_ready`.  
- Submit immediately after `layout_ready` is confirmed via `submit_installation`.  

**Applicability:**  
- Observed in this trajectory: Installing `Runtime`, `Glyph`, and `Font` sequentially before `Layout` enabled successful submission.  
- Resources (work units) were sufficient to complete all steps without voiding the image.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `Layout` be installed without `Glyph` or `Font` if alternative prerequisites exist?  
- **Evidence-Ruled-Out:** Installing `Layout` before `Runtime` would fail (as `Runtime` is required for `Layout` to function, per the observed sequence).  

**Alternative Explanations Preserved:**  
- Other component orders (e.g., `Font` → `Runtime` → `Glyph`) might work, but this trajectory only tested one sequence.  
- The necessity of `Glyph` and `Font` for `Layout` is inferred from this case but not universally proven.  

**Key Constraint:**  
- Always inspect `available_outputs` to confirm prerequisites are met before installing dependent components.
</trajectory_skill>

<trajectory_skill id="CU11-R08">


### Provisional Skill: Layout Installation Prerequisites

**Supported Rules:**
- **Layout dependency chain:** Installing `layout_ready` requires prior installation of `glyph_ready`, `font_ready`, and `text_ready` (observed in steps 1–4). These components must be installed in sequence before `layout_ready` can be achieved.
- **Avoid redundant installations:** Installing components beyond the required output (e.g., `install_export` in step 6) risks voiding the image if prerequisites are unmet. The required output for this task was `layout_ready`, not `export_ready`.

**Applicability:**
- This skill applies to tasks where `layout_ready` is the sole required output. Install only `glyph`, `font`, and `text` as prerequisites. Do not install unrelated components like `export` unless explicitly required.

**Unresolved Cases:**
- The exact prerequisite for `install_export` (step 6) is untested. The failure to install it may stem from a missing dependency (e.g., `print_ready`, `preview_ready`, or another untested component). However, the evidence rules out that `layout_ready` alone satisfies `export`’s prerequisites.

**Alternative Explanations:**
- The `install_export` failure could be due to a missing component not listed in `available_outputs` (e.g., `print_ready`). However, the trajectory does not confirm this, so it remains an untested possibility.
</trajectory_skill>

<trajectory_skill id="CU11-R09">


### Provisional Skill: PDF Installation Dependencies

**Observed Conditions:**  
In the provided trajectory, `pdf_ready` was successfully installed after sequentially installing `runtime_ready`, `glyph_ready`, `font_ready`, and `layout_ready`. Each installation step added the corresponding output to `available_outputs` without voiding the image, suggesting these components were prerequisites for PDF installation in this case. The work order ended with successful submission after all required outputs were ready.

**Supported Rules:**  
- **Installation Order:** The sequence `install_runtime → install_glyph → install_font → install_layout → install_pdf` was valid and completed the task. This implies a possible dependency chain where `pdf_ready` requires prior installation of `runtime`, `glyph`, `font`, and `layout`.  
- **Resource Management:** The order minimized calls (6 steps) and preserved work units, aligning with the goal of using the fewest actions.

**Unresolved Cases & Alternatives:**  
- **Untested Possibilities:** The trajectory does not confirm whether `pdf_ready` could be installed independently or with a subset of the above components (e.g., skipping `glyph` or `layout`). These remain untested and could be valid in other scenarios.  
- **Alternative Dependencies:** The observed sequence might reflect a specific supplier configuration rather than universal dependencies. For example, `runtime_ready` could be a foundational requirement, but `glyph`/`font`/`layout` might be optional in other contexts.  

**Conclusion:**  
This instance supports installing `pdf_ready` after `runtime`, `glyph`, `font`, and `layout`, but does not establish these as universal prerequisites. Future tasks should test minimal required components for `pdf_ready` to distinguish between necessary dependencies and coincidental ordering.
</trajectory_skill>

<trajectory_skill id="CU11-R10">


### Provisional Skill: PDF Installation Dependency Chain

**Observed Rule:**  
Installing `pdf_ready` requires prior completion of `layout_ready` and `raster_ready`, which were not installed in this trajectory. The attempt to install `pdf_ready` directly after `font_ready` and `glyph_ready` failed due to a missing prerequisite, confirming that PDF depends on components outside the initial `runtime_ready` and glyph/font installations.

**Applicability:**  
- **Confirmed Dependencies:** `pdf_ready` cannot be installed without first installing `layout_ready` and `raster_ready` (or their equivalents).  
- **Unresolved Cases:** The exact dependency hierarchy between `layout`, `raster`, and other components (e.g., `export`, `print`) is unspecified.  

**Evidence & Alternatives:**  
- The failure at step 4 rules out installing `pdf_ready` without its prerequisites.  
- Alternative explanations for the missing prerequisite include:  
  - `layout_ready` or `raster_ready` not being installed.  
  - A dependency on `runtime_ready` alone being insufficient for PDF.  

**Preserved Actions:**  
- Reuse `runtime_ready` from starting_stock.  
- Prioritize installing `layout` and `raster` before attempting `pdf`.  
- Avoid redundant installations of non-critical components (e.g., `font`, `glyph`).  

**Untested Possibility:**  
Whether `layout_ready` depends on `raster_ready` or vice versa remains unconfirmed.
</trajectory_skill>

<trajectory_skill id="CU11-R11">


### Provisional Skill: Preview Installation Sequence

**Supported Rules**  
- **Prerequisite Chain Inference**: The trajectory shows that installing `preview_ready` required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and `screen_ready` in sequence. This suggests a potential dependency chain where earlier components (Runtime, Glyph, Font, Layout, PDF, Screen) are prerequisites for Preview.  
- **Submission Timing**: Submission (`submit_installation`) was executed only after `preview_ready` was confirmed in `available_outputs`, aligning with the rule to submit when all requested outputs are ready.  

**Applicability**  
- This sequence applies to work orders requiring `preview_ready` when starting from a blank image (`starting_stock` contains no pre-installed components).  
- The order of installation may be reordered if independent legal installations are permitted, but the trajectory demonstrates one valid path.  

**Unresolved Cases**  
- **Untested Dependencies**: The evidence does not confirm whether all listed components (e.g., `pdf_ready`, `screen_ready`) are strictly required for `preview_ready` or if some could be omitted. Alternative explanations exist (e.g., `pdf_ready` might be unrelated to Preview).  
- **Resource Constraints**: The trajectory used 7 installation steps and 1 submission, but fewer steps might succeed if dependencies are not strictly linear.  

**Observations**  
- All installations in the sequence succeeded without voiding the image, confirming no conflicts in this case.  
- The final submission was accepted, validating the sequence achieved the goal.  

**Preserved Alternatives**  
- Other component orders or subsets might work if dependencies differ.  
- Reuse of `starting_stock` outputs (if present) could reduce steps.
</trajectory_skill>

<trajectory_skill id="CU11-R12">


### Provisional Skill: Preview Installation Prerequisites

**Observed Rule**:  
Installing `preview_ready` requires unmet prerequisites when attempted directly after `glyph_ready`, `font_ready`, and `text_ready` without additional dependencies. The failure at step 4 (candidate_void) confirms that `preview_install` cannot proceed without resolving missing dependencies.

**Applicability**:  
- **Ruled Out**: Preview installation cannot succeed without addressing unlisted prerequisites (e.g., `layout_ready`, `raster_ready`, or other untested components).  
- **Untested Possibility**: The specific missing prerequisite(s) (e.g., `layout`, `raster`, or `runtime` configuration) remain unresolved. Alternative explanations include uninstalled dependencies or incorrect installation order.  

**Constraints**:  
- A single failure does not establish a universal rule. Other trajectories might reveal different dependencies.  
- Reuse of `runtime_ready` (already present) suggests some components may be optional, but `preview` likely depends on untested prerequisites.  

**Preserved Alternatives**:  
- The missing prerequisite could be a non-installed component (e.g., `layout`) or a dependency on `runtime_ready` configuration.  
- Independent installations (e.g., `install_layout` before `install_preview`) may resolve the issue but were not tested here.  

**Action Guidance**:  
Inspect available_outputs and episode_completed_operations to infer missing dependencies before installing `preview`. Avoid direct installation without verifying prerequisites.
</trajectory_skill>

<trajectory_skill id="CU11-R13">


### Provisional Skill: Print Installation Sequence

**Supported Rules & Observations:**  
- **Print dependency on Runtime:** In this case, `install_runtime` was executed before `install_print`, and the Print installation succeeded. This suggests Runtime may be a prerequisite for Print, though this is inferred from a single instance.  
- **Sequential installation of non-conflicting components:** Components like `glyph`, `font`, `text`, and `raster` were installed before Print without causing voids, implying they may not be prerequisites for Print but were part of the workflow.  
- **Submission timing:** Submission occurred only after all required outputs (including `print_ready`) were confirmed in `available_outputs`.  

**Applicability:**  
- Install `runtime` first if Print is the target.  
- Reuse existing outputs (e.g., `runtime_ready`) to avoid redundant installations.  
- Submit only when all required outputs are explicitly listed in `available_outputs`.  

**Unresolved Cases & Alternatives:**  
- **Untested possibilities:** Print may not require all installed components (e.g., `glyph`, `font`, `text`, `raster`). A different sequence (e.g., skipping some components) could also succeed.  
- **Evidence rules out:** Installing Print without Runtime would void the image, as Runtime was required here. However, this is not explicitly stated in the rules and depends on the single observed trajectory.  

**Preservation of Alternatives:**  
- Other dependencies or installation orders (e.g., installing Print directly after Runtime) may exist. This case does not confirm or deny them.
</trajectory_skill>

<trajectory_skill id="CU11-R14">


### Provisional Skill: Print Installation Prerequisite Dependency

**Observed Conditions**  
- The Print component (`install_print`) failed with a `missing_processing_prerequisite` error after installing `glyph`, `font`, `layout`, and `text`.  
- The starting stock included `runtime_ready`, and intermediate steps added `glyph_ready`, `font_ready`, `layout_ready`, and `text_ready` to `available_outputs` before the failed Print installation.  
- No other components (e.g., `export`, `raster`, `pdf`) were installed in this trajectory.  

**Supported Rule**  
- Installing `print_ready` requires unmet prerequisites beyond the installed components (`font`, `glyph`, `layout`, `text`, `runtime`). The failure indicates a dependency on an uninstalled or unverified component.  

**Unresolved Cases**  
- **Untested Possibility**: The missing prerequisite could be a component not installed in this trajectory (e.g., `export`, `raster`, or `pdf`).  
- **Evidence-Ruled Out**: The failure does not confirm that `runtime_ready` alone is insufficient, nor does it prove that `layout_ready` or `text_ready` are unnecessary.  

**Alternative Explanations**  
- The prerequisite might involve a dependency chain requiring sequential installation (e.g., `layout` → `text` → `print`), but the order here was followed.  
- The missing prerequisite could be a hidden dependency (e.g., `export_ready`) not explicitly listed in the tool descriptions.  

**Preserved Scope**  
- Focus on verifying prerequisites for `print_ready` in future tasks, ensuring all dependencies are explicitly installed before attempting `install_print`.
</trajectory_skill>

<trajectory_skill id="CU11-R15">


### Provisional Skill: Raster Installation Sequence

**Supported Rules:**
- **Observations:** In the successful trajectory, `raster_ready` was achieved by installing `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and finally `raster_ready` in sequence. This suggests that these components may be prerequisites or part of a dependency chain for `raster_ready`, though not explicitly stated in the tool definitions.
- **Applicability:** If the required output is `raster_ready`, installing the listed components in this order (or a subset) may be necessary to avoid irreversible failure. The example shows that skipping any step (e.g., installing only `raster_ready` directly) is untested and could fail due to missing prerequisites.
- **Unresolved Cases:** The trajectory does not confirm whether intermediate components like `glyph_ready` or `font_ready` are strictly required for `raster_ready` or if they were installed for unrelated reasons (e.g., prior task conventions). Alternative explanations include the possibility that some components were installed redundantly or for unrelated outputs.

**Key Inference:**  
The observed steps suggest a potential dependency chain for `raster_ready`, but this is not explicitly defined in the toolset. The evidence **does not rule out** that fewer components could suffice, but the example demonstrates a working sequence. Future tasks should test minimal subsets (e.g., `runtime_ready` + `raster_ready`) to validate dependencies.
</trajectory_skill>

<trajectory_skill id="CU11-R16">


### Provisional Skill: Prerequisite Dependency for Preview Installation

**Observations Established:**  
- Installing `preview_ready` when `raster_ready` is already achieved triggers a `missing_processing_prerequisite` error.  
- The trajectory shows that `preview_install` failed despite having `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, and `text_ready` available.  
- The required output (`raster_ready`) was successfully achieved in **step 5**, but the work order continued with an unnecessary `install_preview` step, leading to termination.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `preview_install` requires a specific prerequisite (e.g., `export_ready` or `print_ready`) not present in the available outputs.  
- **Ruled Out:** The assumption that `preview_install` could proceed with the existing `font`, `glyph`, `layout`, `raster`, `runtime`, and `text` components.  

**Supported Rules:**  
1. **Submission Priority:** Submit immediately when the required output (`raster_ready`) is achieved, avoiding unnecessary installations.  
2. **Dependency Caution:** Installing components beyond the required output (e.g., `preview`) risks failure if their prerequisites are not explicitly verified.  

**Unresolved Cases:**  
- The exact prerequisites for `preview_install` remain unspecified in the tool definitions, requiring further testing to confirm dependencies.  

**Actionable Insight:**  
Prioritize submission once the required output is met, and avoid speculative installations unless prerequisites are explicitly confirmed via `inspect`.
</trajectory_skill>

<trajectory_skill id="CU11-R17">


### Provisional Skill: Screen Installation Dependency Sequence

**Observed Rule:**  
Installing the `Screen` component successfully requires prior installation of `Runtime`, `Glyph`, `Font`, `Layout`, and `PDF` components in sequence, as evidenced by the step-by-step completion in trajectory `CU11-R17`. The order of installation in this case did not trigger irreversible failure, and submission succeeded after all prerequisites were met.

**Applicability:**  
This sequence suggests that `Screen` may depend on foundational components (`Runtime`, `Glyph`, `Font`) and higher-level utilities (`Layout`, `PDF`) being present. However, the public task context does not explicitly define dependencies between components, so this remains an inferred pattern from this single successful case.

**Unresolved Cases:**  
- **Untested Possibility:** Could `Screen` be installed directly without prior installation of `Runtime`, `Glyph`, etc.? This trajectory does not test this, so it remains an open question.  
- **Ruled Out:** Installing a component that is already ready (e.g., re-installing `Runtime` after it is ready) would void the image, but this was not attempted here.  

**Alternative Explanations:**  
- The observed sequence might reflect a coincidental order rather than a required dependency chain.  
- Other components (e.g., `Export`, `Preview`) might also be prerequisites in different contexts, but this case does not test them.  

**Preserved Inputs/Operations:**  
- Reuse of `available_outputs` (e.g., `runtime_ready` after installation).  
- Submission only after `screen_ready` was confirmed.  

This skill is provisional and context-specific; further evidence is needed to generalize dependencies.
</trajectory_skill>

<trajectory_skill id="CU11-R18">


### Provisional Skill: Screen Installation Prerequisite Dependency

**Supported Rules:**
- **Observation:** Installing `install_screen` failed with a "missing_processing_prerequisite" error after `font_ready`, `glyph_ready`, and `runtime_ready` were available. This indicates that `screen_ready` depends on at least one additional unmet prerequisite not present in the observed `available_outputs`.
- **Applicability:** The failure rules out that `font_ready`, `glyph_ready`, and `runtime_ready` alone are sufficient for `screen_ready`. It confirms that installing `screen_ready` requires verifying unlisted dependencies beyond the observed components.
- **Unresolved Cases:** The specific missing prerequisite (e.g., `layout_ready`, `text_ready`, or another component) remains undetermined. Alternative explanations (e.g., a dependency on an uninstalled component or an installation order constraint) are preserved.

**Actionable Insight:**  
Before attempting `install_screen`, inspect for unmet dependencies not explicitly listed in `available_outputs`. The evidence does not confirm or rule out specific missing components, so further testing with additional installations (e.g., `install_layout`, `install_text`) is required to resolve the dependency chain.
</trajectory_skill>

<trajectory_skill id="CU11-R19">


### Provisional Skill: Text Installation Dependency Chain

**Observed Rule:**  
To achieve `text_ready`, the components `runtime_ready`, `glyph_ready`, and `font_ready` must be installed in sequence before `install_text` is executed. This trajectory confirms that installing these prerequisites in the order Runtime → Glyph → Font enables successful Text installation.

**Applicability:**  
- **Required Prerequisites:** The evidence rules out installing `text_ready` without first installing `runtime_ready`, `glyph_ready`, and `font_ready`.  
- **Order Sensitivity:** While the observed sequence (Runtime → Glyph → Font) succeeded, the instructions allow reordering of "independent legal installations." This case does not test whether alternative orders (e.g., Font → Glyph → Runtime) would also work.  

**Unresolved Cases:**  
- **Parallel Installation:** It is unclear if prerequisites could be installed in parallel (e.g., Runtime + Font simultaneously) to reduce calls.  
- **Redundant Steps:** The trajectory does not test whether installing `runtime_ready` is strictly necessary or if `text_ready` could be achieved via another pathway (e.g., direct installation if `runtime_ready` is not required).  

**Preserved Alternatives:**  
- The dependency graph may include untested prerequisites (e.g., `layout_ready` or `screen_ready`).  
- The observed sequence might be a subset of a broader dependency tree.  

**Action Guidance:**  
Reuse completed outputs (`runtime_ready`, `glyph_ready`, `font_ready`) to avoid redundant installations. Submit only when `text_ready` is confirmed in `available_outputs`.
</trajectory_skill>

<trajectory_skill id="CU11-R20">


### Provisional Skill: Text Installation Dependency

**Supported Rules:**
- **Text readiness** can be achieved independently by installing the `install_text` component, provided `runtime_ready` is already present (as in the starting stock).
- **Unnecessary installations** (e.g., `install_screen`) may trigger irreversible failure if they depend on unmet prerequisites, even if the required output (`text_ready`) is already satisfied.

**Applicability:**
- The trajectory confirms that installing `text_ready` is sufficient for the target `Deliver the workstation with Text ready for use` when `runtime_ready` is pre-existing.
- Installing components beyond the required output (e.g., `install_screen`) risks failure due to untested dependencies (e.g., missing prerequisites for `screen_ready`).

**Unresolved Cases:**
- The exact prerequisites for `install_screen` are not tested here. The evidence only rules out installing `screen_ready` in this specific context, not universally.
- Alternative explanations for the failure include: (1) `screen_ready` requiring `text_ready` but also another unmet dependency, or (2) a conflict between `text_ready` and `screen_ready` in this configuration.

**Observations:**
- Steps 1–3 (installing `glyph`, `font`, and `text`) succeeded, confirming `text_ready` is achievable without voiding the image.
- Step 4 (installing `screen`) failed due to `missing_processing_prerequisite`, indicating a dependency not met (e.g., possibly `layout_ready` or `runtime_ready` in a different state). 

**Preserved Alternatives:**
- The failure does not rule out scenarios where `screen_ready` could be installed if its prerequisites are explicitly addressed.
</trajectory_skill>