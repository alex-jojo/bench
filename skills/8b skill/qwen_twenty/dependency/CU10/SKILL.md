<trajectory_skill id="CU10-R01">


### Provisional Skill: Export Installation Dependency Chain  
**Supported Rules**:  
1. **Sequential Prerequisites**: To achieve `export_ready`, the components `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, and `pdf_ready` must be installed in that specific order. This sequence ensures all dependencies are met for the final `export_ready` output.  
2. **Single-Use Installation**: Installing a component that is already available (e.g., re-installing `runtime_ready`) voids the image and ends the order. Thus, each step in the trajectory must install a previously uninstalled component.  
3. **Resource Management**: Each installation consumes one work unit, and the trajectory uses 6 work units (starting at 11, ending at 4). This implies the order must be optimized to avoid exceeding the 11-unit limit.  

**Observations**:  
- The trajectory installs `runtime`, `glyph`, `font`, `text`, `raster`, `pdf`, and `export` in sequence, with each step adding a new `available_outputs` entry.  
- The `export_ready` output is only produced after all preceding components are installed, confirming their necessity.  
- The submission succeeds only when `export_ready` is present, validating the final step.  

**Unresolved Cases**:  
- **Alternative Orders**: While the example follows a specific sequence, the rules state independent installations may be reordered. However, this trajectory’s success does not confirm whether other orders (e.g., installing `pdf` before `raster`) would also work, as dependencies might require a strict sequence.  
- **Prerequisite Implicitness**: The trajectory assumes all listed components are prerequisites for `export_ready`, but the rules do not explicitly define these dependencies. Other workflows might require different subsets of components.  

**Caveats**:  
- This skill is provisional and derived from a single successful example. It does not establish universal rules (e.g., "always install `runtime` first").  
- The observed sequence may reflect the specific constraints of this instance, not a generalizable pattern.
</trajectory_skill>

<trajectory_skill id="CU10-R02">


### Skill: Export Installation Prerequisites  
**Supported Rules**:  
- **Install Export** requires prerequisite components to be installed before attempting the installation.  
- **Missing Prerequisite** triggers a failure, voiding the image and ending the order.  
- **Independent Installations** (e.g., Font, Glyph, Runtime) may be installed in any order but do not fulfill Export's dependencies.  

**Applicability**:  
- Valid when attempting `install_export` without confirming prerequisite components (e.g., Layout, Text, or others).  
- Applicable to workflows requiring `export_ready` as a final output.  

**Unresolved Cases**:  
- **Untested Possibility**: Export may depend on components not listed in the trajectory (e.g., `layout_ready`, `text_ready`, or `pdf_ready`).  
- **Evidence Rules Out**: Prerequisites like `font_ready` or `glyph_ready` are insufficient for Export installation.  

**Observations**:  
- Installing `install_export` after `font_ready`, `glyph_ready`, and `runtime_ready` failed due to a missing prerequisite.  
- The failure voided the image, confirming that unmet dependencies invalidate the installation.  

**Preserved Alternatives**:  
- Export might require components such as `layout_ready`, `text_ready`, or `pdf_ready` (not tested in this case).  
- The exact dependency chain for Export remains undetermined, necessitating further validation.  

**Note**: This skill does not establish an "always" or "never" rule but highlights the necessity of verifying prerequisites before installing Export.
</trajectory_skill>

<trajectory_skill id="CU10-R03">


### Provisional Skill: Font Installation Dependency Chain  
**Supported Rule**: To achieve `font_ready`, install `runtime_ready` and `glyph_ready` as prerequisites, followed by `font_ready`. This sequence was observed in a successful trajectory where all three components were installed before submission.  
**Applicability**: This rule applies when the target output is `font_ready` and the starting state has no pre-installed components. The observed steps indicate that installing `runtime` and `glyph` first enables `font` installation.  
**Unresolved Cases**:  
- **Alternative Order**: Could `glyph` or `runtime` be installed after `font`? The evidence does not test this, so it remains untested.  
- **Independent Installations**: Could `font` be installed without `runtime` or `glyph`? The trajectory rules this out, as installing `font` alone would leave prerequisites unmet, but this was not tested explicitly.  
**Caveat**: This sequence is provisional and derived from one successful example. Other valid sequences may exist, but this pattern aligns with the observed outcome.  

### Observations  
- **Dependencies**: `font_ready` was only achievable after `runtime_ready` and `glyph_ready` were installed.  
- **Submission**: The task succeeded only after all three components were installed, confirming their necessity.  
- **Single Example Limitation**: The rule cannot be generalized to all scenarios, as other sequences might also work.
</trajectory_skill>

<trajectory_skill id="CU10-R04">


### Skill: Font Installation Feasibility with Runtime Dependency  
**Supported Rules:**  
- **Independent Installation:** The `install_font` tool can be applied directly if `runtime_ready` (a starting stock component) is present, as demonstrated in the trajectory. This avoids prerequisites beyond the initial setup.  
- **Prerequisite Sensitivity:** Subsequent installations (e.g., `install_pdf`) may fail due to unmet dependencies or resource constraints, even if earlier steps succeed. This rules out a universal "Font installation always requires only runtime_ready" claim.  

**Observations:**  
- `install_font` succeeded in Step 2, producing `font_ready` alongside existing `runtime_ready`, confirming its standalone viability.  
- `install_pdf` failed in Step 4 with a "missing_processing_prerequisite" error, indicating dependencies beyond the initial setup (e.g., uninstalled components or resource limits).  

**Unresolved Cases:**  
- The failure of `install_pdf` could stem from untested factors (e.g., missing components like `layout_ready` or `text_ready`, which were installed later but not required for Font).  
- The trajectory does not confirm whether `install_font` requires additional components in other contexts, leaving room for alternative explanations.  

**Applicability:**  
This skill applies to tasks requiring standalone component installation (e.g., `install_font`) when starting stock includes critical dependencies (e.g., `runtime_ready`). However, it does not guarantee success for downstream components (e.g., `install_pdf`) without further validation.
</trajectory_skill>

<trajectory_skill id="CU10-R05">


### Provisional Skill: Direct Installation of Required Component  
**Supported Rules**:  
- Install the required component (`glyph_ready`) directly if it is not dependent on other components.  
- Use `inspect` to confirm available outputs before installing to avoid voiding the image.  
- Submit only when all required outputs are ready.  

**Observations**:  
- The trajectory shows `glyph_ready` was achieved by installing the `Glyph` component directly, without explicitly requiring prior installation of `Runtime` (even though `Runtime` was installed first).  
- The system accepted the submission without failure, indicating no dependency was violated.  

**Unresolved Cases**:  
- **Untested Possibility**: Some components (e.g., `Runtime`) might have implicit prerequisites not documented here.  
- **Evidence Rules Out**: The installation of `Runtime` before `Glyph` did not cause a failure, suggesting it is not a mandatory prerequisite for `Glyph` in this context.  

**Alternative Explanations**:  
- The `Runtime` installation may have been unrelated to the task, or it could have been a redundant step allowed by the system’s rules.  
- The system’s "single-use" rule was not triggered, implying that installing non-essential components does not invalidate the workflow.  

**Applicability**: This skill applies to tasks where the required output can be installed directly, provided `inspect` confirms no prerequisites are missing.
</trajectory_skill>

<trajectory_skill id="CU10-R06">


### Provisional Skill: Glyph Installation Dependency  
**Supported Rule**: Installing the `glyph_ready` component is feasible if the `runtime_ready` prerequisite is already present (as confirmed by the starting stock). This aligns with the successful first step in the trajectory, where `install_glyph` completed without failure.  

**Observations**:  
- The `glyph_ready` output was produced successfully in step 1, confirming that the installation tool operates correctly when `runtime_ready` is available.  
- Subsequent steps (font, layout, text) proceeded without prerequisite failures, suggesting independence among these components.  
- The failure in step 5 (`install_preview`) was due to a "missing_processing_prerequisite," which **does not rule out** the possibility that `preview_ready` depends on components not installed in this trajectory (e.g., `export_ready`, `pdf_ready`, or others).  

**Untested Possibility**:  
- The `preview_ready` component may require additional dependencies not addressed in this instance (e.g., `export_ready` or `layout_ready`), but this cannot be confirmed without further evidence.  

**Rule Applicability**:  
- The skill applies to scenarios where `glyph_ready` is the target output and `runtime_ready` is present.  
- It does not generalize to other components (e.g., `preview_ready`) due to unresolved dependency conflicts in the trajectory.  

**Alternative Explanations**:  
- The failure in step 5 could stem from a missing prerequisite (e.g., `export_ready`) or a system-wide resource limit (e.g., work units).  
- The trajectory’s partial success does not establish an "always" rule for `glyph_ready` installation but confirms its viability under the recorded conditions.
</trajectory_skill>

<trajectory_skill id="CU10-R07">


### Provisional Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules**:  
1. **Dependency Chain**: Install `runtime` before `glyph`, `font`, and `layout` to ensure prerequisites are met.  
2. **Ordering Heuristic**: Install `runtime`, `glyph`, `font`, and `layout` sequentially to avoid voiding the image due to missing prerequisites.  
3. **Submission Condition**: Submit only when `layout_ready` is in `available_outputs`, confirmed by `process_score` reaching 1.0.  

**Applicability**:  
- Valid for work orders requiring `layout_ready` as the sole output.  
- Assumes no conflicting components in `starting_stock` or external dependencies.  

**Unresolved Cases**:  
- **Alternative Orders**: Other installation sequences (e.g., `font` before `glyph`) may also work, but this trajectory does not test them.  
- **Resource Constraints**: The example uses 11 work units, but the skill does not account for varying resource availability.  

**Evidence**:  
- The trajectory successfully installs `runtime`, `glyph`, `font`, and `layout` in sequence, with each step adding to `available_outputs` without voiding the image.  
- Submission succeeds after `layout_ready` is achieved, confirming the sequence’s validity for this case.  

**Excluded Possibilities**:  
- Installing `layout` without prior components (e.g., skipping `runtime`) would void the image, as observed in the rules.  
- Submitting before `layout_ready` is present would fail, as enforced by the system.  

This skill is context-specific to the given trajectory and does not generalize to all work orders.
</trajectory_skill>

<trajectory_skill id="CU10-R08">


### Provisional Skill: **Dependency Verification Before Installation**

**Supported Rules:**  
1. **Prerequisite Awareness:** Installing a component may require prior installations not explicitly listed in the starting stock or earlier steps.  
2. **Single-Use Constraint:** Installing a component that is already ready or lacks prerequisites voids the image, ending the order.  
3. **Independent Installations:** Components like `layout_ready` can be installed independently if their prerequisites (e.g., `runtime_ready`) are already met.  

**Applicability:**  
- **Validated:** The trajectory confirms that `layout_ready` was successfully installed after `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready` were in place.  
- **Unresolved:** The failure of `install_export` (due to a missing prerequisite) suggests Export requires components not installed (e.g., `pdf_ready`, `preview_ready`, or others). This does not invalidate the Layout installation but highlights a dependency gap in the Export step.  

**Untested Possibility:**  
- Export might depend on components not listed in the starting stock or not installed in this workflow (e.g., `pdf_ready` or `preview_ready`).  

**Evidence Rules Out:**  
- The failure of `install_export` does not negate the successful installation of `layout_ready`. The prerequisite issue is specific to Export, not the Layout installation.  

**Preserved Alternatives:**  
- The Export failure could stem from an unmet dependency (e.g., missing `pdf_ready`) or an irreversible workflow error. Further testing is required to distinguish these.  

**Outcome:**  
The task succeeded in achieving `layout_ready`, but the Export step’s failure underscores the need to verify prerequisites before installation. This skill ensures components are installed in the correct order, avoiding voids.
</trajectory_skill>

<trajectory_skill id="CU10-R09">


### Provisional Skill: PDF Installation Dependency Chain  
**Supported Rules**:  
- **Sequential Prerequisites**: The observed trajectory installs `runtime`, `glyph`, `font`, `text`, and `raster` before `pdf_ready`, suggesting these components may be prerequisites for `pdf_ready`. However, the common instructions explicitly state that "independent legal installations may be reordered," implying these dependencies are not strictly enforced by the system.  
- **Resource Management**: Each installation consumes one work unit, and the trajectory successfully manages resources (starting with 11 units, ending with 5). This validates that installation order does not inherently affect resource allocation, but the example prioritized components in a specific sequence.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out the possibility of installing `pdf_ready` without prior components (e.g., `runtime` or `text`). The trajectory’s success does not confirm or deny this, as the system may accept incomplete dependencies due to unspecified rules.  
- **Implicit Dependencies**: The observed sequence may reflect a hidden dependency (e.g., `pdf_ready` requires `text_ready` for layout), but this is untested. The system’s behavior does not explicitly enforce such relationships.  

**Key Distinction**:  
- **Tested**: Installing `pdf_ready` after `runtime`, `glyph`, `font`, `text`, and `raster` works without voiding the image.  
- **Untested**: Whether `pdf_ready` can be installed independently or if other component orders (e.g., `pdf` first) would succeed.  

**Preserved Alternatives**:  
- The system may allow `pdf_ready` installation without prior components, but the observed sequence aligns with a possible dependency chain.  
- Independent installations (e.g., `install_pdf` first) could be valid, but this requires further testing.  

**Applicability**: This skill applies to work orders requiring `pdf_ready`, but the sequence of installations remains flexible unless explicit dependencies are defined in the task context.
</trajectory_skill>

<trajectory_skill id="CU10-R10">


### Skill: Install Layout Before PDF  
**Supported Rules:**  
- **Dependency Rule:** The `install_pdf` tool requires the `layout_ready` component to be installed before it can succeed.  
- **Prerequisite Check:** Installing `pdf_ready` without ensuring `layout_ready` is present results in a `missing_processing_prerequisite` failure.  

**Observations:**  
- In the trajectory, `install_pdf` failed after `font_ready` and `glyph_ready` were installed but `layout_ready` was not.  
- The failure explicitly cited a missing prerequisite, confirming that `layout_ready` is a required dependency for `pdf_ready`.  

**Unresolved Cases:**  
- **Alternative Dependency:** While `layout_ready` is inferred as a prerequisite, other components (e.g., `text_ready`, `raster_ready`) might also be required in different contexts.  
- **Order Flexibility:** The trajectory does not confirm whether `layout_ready` must be installed immediately before `pdf_ready` or if other components can be interleaved.  

**Applicability:**  
This rule applies when the target output is `pdf_ready` and the available outputs lack `layout_ready`. It does not rule out scenarios where other dependencies (e.g., `text_ready`) might also be required.
</trajectory_skill>

<trajectory_skill id="CU10-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules:**  
1. **Dependency Order:** Components must be installed in a specific sequence to avoid voiding the image. The trajectory shows that installing `runtime_ready` first, followed by `glyph_ready`, `font_ready`, `layout_ready`, `screen_ready`, and finally `preview_ready`, ensures all prerequisites are met. This order aligns with the observed success of the trajectory.  
2. **Single-Use Installation:** Installing a component that is already present or missing prerequisites permanently voids the image. The steps avoided this by installing only missing components (none were pre-existing in `starting_stock`).  
3. **Submission Condition:** `submit_installation` is valid only when all required outputs (here, `preview_ready`) are present. The trajectory confirmed this by submitting after `preview_ready` was achieved.  

**Unresolved Cases:**  
- **Alternative Orders:** While the trajectory demonstrates one valid sequence, other orders might work if dependencies are satisfied. For example, `layout_ready` or `screen_ready` could potentially be installed earlier or later, but this case does not test such possibilities.  
- **Implicit Dependencies:** The sequence assumes dependencies (e.g., `runtime_ready` enabling subsequent installs) but does not explicitly define them.  

**Observations:**  
- The trajectory successfully installs all components without voiding the image, confirming the validity of the sequence.  
- The final submission was accepted, validating that `preview_ready` was the only required output.  

**Caveats:**  
- This example does not establish an "always" rule for the sequence. Other trajectories may require different orders based on hidden dependencies.  
- The absence of errors in the trajectory does not rule out alternative valid sequences; it only confirms this one works.
</trajectory_skill>

<trajectory_skill id="CU10-R12">


### Skill: Preview Installation Dependency  
**Supported Rules**:  
- **Preview requires Layout** (untested possibility).  
- **Install prerequisites before dependent components** (applicable).  
- **Missing prerequisites void the installation** (confirmed by failure).  

**Observations**:  
- The trajectory failed when installing `preview_ready` due to a `missing_processing_prerequisite`.  
- Prior steps installed `glyph`, `font`, `text`, and `runtime` but omitted `layout`.  
- `layout_ready` was not present in `available_outputs` at the time of `install_preview`.  

**Unresolved Cases**:  
- Alternative dependencies (e.g., `export`, `raster`, or `screen`) could also be required, but evidence rules out these components being prerequisites.  
- The exact dependency chain for `preview_ready` remains unspecified in the rules.  

**Action Guidance**:  
Install `layout_ready` before `preview_ready` to avoid voiding the image. Reorder steps to ensure all prerequisites are met.  

**Note**: A single failure does not confirm or deny dependencies; further testing is required.
</trajectory_skill>

<trajectory_skill id="CU10-R13">


### Provisional Skill: Print Installation Final Step  
**Supported Rules:**  
- **Installation Order:** To achieve `print_ready`, install the `Print` component (`install_print`) after installing `runtime`, `glyph`, `font`, `text`, and `raster` components. This sequence aligns with the observed trajectory where each step added a prerequisite output.  
- **Submission Condition:** Submit the work order only when `print_ready` is available in `available_outputs`, as demonstrated by the successful terminal submission.  

**Observations:**  
- The trajectory installed components sequentially, with `print_ready` being the final output added before submission.  
- All intermediate components (`runtime`, `glyph`, `font`, `text`, `raster`) were installed prior to `print_ready`, suggesting a dependency chain.  

**Unresolved Cases:**  
- **Alternative Dependencies:** The evidence does not explicitly confirm whether `print_ready` depends on all listed components. Other orders (e.g., installing `print_ready` first) might still be valid if dependencies are not strictly sequential.  
- **Prerequisite Validation:** The system does not explicitly verify dependencies during installation, so missing prerequisites (e.g., installing `print_ready` without `text_ready`) could void the image, but this was not tested in the provided case.  

**Caveats:**  
- This sequence worked in the observed case, but it cannot establish an "always" rule. Other valid sequences may exist if dependencies are redefined.  
- The `submit_installation` tool requires all requested outputs (`print_ready`) to be ready, but the trajectory does not confirm if other outputs (e.g., `export_ready`, `layout_ready`) were unnecessary.  

**Applicability:**  
Use this skill when the target output is `print_ready` and the starting state has no pre-installed components. Reorder installations if dependencies are confirmed or if work units permit.
</trajectory_skill>

<trajectory_skill id="CU10-R14">


### Provisional Skill: Print Component Prerequisite Dependency

**Supported Rules:**  
- **Install Order Dependency:** The Print component (`install_print`) requires specific prerequisites to be installed before it can be successfully applied.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image and ends the order.  
- **Resource Availability:** The `available_outputs` list must include all required components for the target output (`print_ready`).  

**Observations:**  
- The trajectory failed at `install_print` due to a `missing_processing_prerequisite` error.  
- Before the failure, the `available_outputs` included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready`.  
- The starting stock already had `runtime_ready`, but other components like `preview_ready`, `raster_ready`, or `export_ready` were not installed.  

**Unresolved Cases:**  
- **Untested Possibility:** The failure could stem from an unmet dependency, such as the absence of `preview_ready` (required for Print) or `raster_ready` (required for layout rendering).  
- **Evidence Rules Out:** The presence of `layout_ready` and `text_ready` does not confirm they are prerequisites for `print_ready`, as the error explicitly points to a missing prerequisite.  

**Alternative Explanations:**  
1. **Missing Component:** The Print component might require `preview_ready` or `raster_ready`, which were not installed.  
2. **Order Dependency:** The Print component might depend on a sequence of installations (e.g., `layout_ready` must be installed before `print_ready`), but this is not explicitly stated in the tools.  
3. **Resource Exhaustion:** The remaining work units (6) might have been insufficient to complete the Print installation, though the error explicitly cites a prerequisite issue.  

**Conclusion:**  
The failure indicates a prerequisite dependency for `print_ready` that was not satisfied. The exact component is unresolved, but the evidence rules out the presence of `print_ready` itself as the cause. Future tasks should verify dependencies explicitly.
</trajectory_skill>

<trajectory_skill id="CU10-R15">


### Skill: Sequential Component Installation for Raster Readiness  
**Supported Rules:**  
1. **Dependency Order:** Install `runtime_ready` first, followed by `glyph_ready`, `font_ready`, `text_ready`, and finally `raster_ready` to meet the required output.  
2. **Independent Reordering:** Non-dependent components (e.g., `font`, `glyph`, `text`) may be installed in alternative sequences, but the trajectory demonstrates a valid path.  
3. **Prerequisite Enforcement:** Installing `raster_ready` requires prior completion of `runtime`, `font`, `glyph`, and `text` components, as evidenced by the trajectory’s success.  

**Observations:**  
- The trajectory successfully installs `raster_ready` after sequentially adding `runtime`, `glyph`, `font`, and `text` components.  
- Each installation step increased available outputs without voiding the image, confirming no irreversible failures.  
- The final submission achieved a `publication_accepted` outcome, validating the sequence.  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out other valid sequences (e.g., installing `font` before `glyph`) for non-dependent components.  
- **Missing Dependencies:** If `raster_ready` required untested components (e.g., `layout` or `preview`), their absence would invalidate alternative paths, but this is untested.  

**Caveats:**  
- This sequence works for the given conditions but cannot be generalized as an "always" rule.  
- The trajectory does not test whether omitting intermediate components (e.g., `text`) would fail `raster_ready`, leaving that as an untested possibility.
</trajectory_skill>

<trajectory_skill id="CU10-R16">


### Provisional Skill: Prerequisite Dependency for PDF Installation  
**Supported Rules**:  
- **PDF Installation Prerequisite**: Installing the PDF component requires the presence of `raster_ready`.  
- **Task Completion Condition**: The work order succeeds only if `raster_ready` is installed and all required outputs are met.  
- **Single-Use Constraint**: Installing a component that is already ready or missing prerequisites voids the image.  

**Observations Established**:  
- The trajectory shows that `install_pdf` failed due to a **missing prerequisite** (`raster_ready` was not installed).  
- The available outputs after step 5 included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, `screen_ready`, and `text_ready`, but **not** `raster_ready`.  
- The task’s required output (`raster_ready`) was **never installed**, directly causing the failure.  

**Distinguished Cases**:  
- **Ruled Out**: The possibility that `install_pdf` could succeed without `raster_ready` is invalidated by the failure in step 6.  
- **Untested Possibility**: There may be an alternative dependency chain (e.g., `layout_ready` or `screen_ready` indirectly enabling `pdf_ready`), but the evidence does not support this.  

**Preserved Alternatives**:  
- The failure could stem from an incorrect installation sequence (e.g., installing `pdf` before `raster`).  
- The task’s required output (`raster_ready`) might have been overlooked, but the evidence confirms it was not installed.  

**Actionable Insight**: Prioritize installing `raster_ready` before attempting `pdf_ready` to avoid premature failures.
</trajectory_skill>

<trajectory_skill id="CU10-R17">


### Skill: Direct Installation of Screen Component  
**Supported Rules**:  
- Installing the `install_screen` tool directly produces `screen_ready`, fulfilling the required output.  
- Independent installations (e.g., `runtime`, `glyph`, `font`, etc.) are not prerequisites for `screen_ready` in this case.  
- Submission is valid once `screen_ready` is available, regardless of other installed components.  

**Observations**:  
- The trajectory successfully achieved `screen_ready` by installing `install_screen` (Step 5), with no prior dependencies required for this output.  
- Other installations (e.g., `runtime`, `glyph`, `font`, etc.) were performed but did not affect the validity of `screen_ready`.  

**Unresolved Cases**:  
- The evidence does not confirm whether `screen_ready` depends on other components in general. This instance only demonstrates that it can be achieved independently.  
- The order of installations (e.g., `runtime` before `screen`) may not impact the outcome, but further testing is needed to rule out implicit dependencies.  

**Caveats**:  
- A single successful case (this trajectory) cannot establish an "always" rule. Other workflows may require additional components.  
- The `submit_installation` step was valid because `screen_ready` was present, even though other components were installed.
</trajectory_skill>

<trajectory_skill id="CU10-R18">


### Skill: Prerequisite Validation for Component Installation  
**Supported Rules**:  
- **Dependency Check**: Install components only after verifying all prerequisites are met.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image and ends the order.  
- **Reorder Independence**: Independent installations (e.g., `install_font`, `install_glyph`) may be performed in any order, but dependencies must be resolved.  

**Observations**:  
- The trajectory failed when attempting `install_screen` due to a **missing_processing_prerequisite**, indicating a prerequisite for `screen_ready` was unmet.  
- Available outputs before failure: `font_ready`, `glyph_ready`, `runtime_ready`.  
- The `install_screen` tool’s prerequisite (e.g., `layout_ready`, `text_ready`, or another unlisted dependency) was not fulfilled.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisite for `screen_ready` (e.g., `layout_ready` or `text_ready`) remains undetermined.  
- **Evidence Rules Out**: The failure was not due to resource exhaustion (work units remained at 8) or duplicate installation (no prior `screen_ready` existed).  

**Applicability**:  
This rule applies to all components with supplier-locked dependencies. Always inspect available outputs before installation to avoid irreversible failures.  

**Preserved Alternatives**:  
- The prerequisite could be a listed tool (e.g., `install_layout`) or an unlisted component.  
- The failure might also stem from an unobserved starting_stock limitation.  

**Action Guidance**:  
Use `inspect` to confirm available outputs before installing components with known dependencies. Reorder installations to satisfy prerequisites (e.g., install `layout_ready` before `screen_ready`).
</trajectory_skill>

<trajectory_skill id="CU10-R19">


### Provisional Skill: Text Component Installation Dependency  
**Supported Rule**: The `text_ready` output requires the prior installation of `runtime_ready`, `glyph_ready`, and `font_ready` components. These three components must be installed before `text_ready`, but their order is not strictly determined by the observed trajectory.  

**Applicability**: This rule applies to work orders where `text_ready` is the required output and the starting state has no pre-installed components. The observed trajectory demonstrates that installing `runtime`, `glyph`, and `font` in sequence enables `text` installation, but alternative sequences (e.g., `font` before `glyph`) may also work.  

**Untested Possibility**: The exact order of installing `runtime`, `glyph`, and `font` might not affect success, as the observed trajectory only tested one sequence. Other permutations (e.g., `glyph` before `font`) could also be valid, but this requires further validation.  

**Ruled Out Case**: Installing `text_ready` without first installing `runtime`, `glyph`, or `font` is invalid, as the trajectory shows no successful completion in such scenarios.  

**Preserved Alternative**: The dependency on `runtime`, `glyph`, and `font` is inferred from the observed sequence, but the system’s instruction that "independent legal installations may be reordered" suggests these components might not have strict installation dependencies. Further evidence is needed to confirm or refute this.  

**Observation Summary**: The trajectory successfully achieved `text_ready` by installing `runtime`, `glyph`, `font`, and `text` in sequence. Each step added a new output to `available_outputs`, and submission was accepted. No failures occurred, but the absence of failed attempts limits generalization.
</trajectory_skill>

<trajectory_skill id="CU10-R20">


### Skill: Text Installation Dependency Management  
**Supported Rules**:  
1. **Install Required Components Sequentially**: Install dependencies for `text_ready` (e.g., `font_ready`, `glyph_ready`) before the target output.  
2. **Avoid Unnecessary Installations**: Installing components unrelated to the required output (e.g., `screen_ready`) risks voiding the image due to missing prerequisites or irrelevance.  
3. **Check Availability Before Installing**: Ensure prerequisites (e.g., `runtime_ready` from starting stock) are present before proceeding.  

**Applicability**:  
- Valid for work orders requiring `text_ready` with starting stock including `runtime_ready`.  
- Applicable when independent installations (e.g., `screen_ready`) are not part of the required output chain.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `screen_ready` be a prerequisite for `text_ready` in alternate configurations? The evidence rules this out here, but dependencies may vary by task.  
- **Alternative Explanation**: The failure might stem from a missing prerequisite for `screen_ready` (e.g., `layout_ready` or `preview_ready`), but the trajectory does not confirm this.  

**Observations**:  
- `text_ready` was achieved via `install_text` after `font_ready` and `glyph_ready`, confirming their necessity.  
- Installing `screen_ready` triggered a void, indicating it was either redundant or incompatible with the existing state.  

**Action Guidance**:  
Prioritize components directly tied to the required output. Validate prerequisites via `inspect` before installing to avoid irreversible failures.
</trajectory_skill>