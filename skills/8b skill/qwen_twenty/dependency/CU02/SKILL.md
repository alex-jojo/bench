<trajectory_skill id="CU02-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules:**  
1. **Dependency Order:** Install components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`. This order ensures prerequisites are met for subsequent installations.  
2. **Prerequisite Validation:** Each installation step must check if the component is missing and not already ready (e.g., `runtime_ready` is added before `glyph_ready`).  
3. **Final Submission:** Once `export_ready` is installed, submit the image only if all required outputs (e.g., `font_ready`, `layout_ready`, etc.) are present.  

**Observations Establish:**  
- The trajectory successfully installs all components without irreversible failures, confirming the sequence is valid for this case.  
- The `export_ready` component is installed last, aligning with the target output, and submission succeeds when all dependencies are fulfilled.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., installing `export` before `pdf`) may or may not work. This case does not rule out such possibilities.  
- The necessity of installing all components (e.g., `runtime`, `font`, `text`) before `export` is implied by the success of this path but not universally proven.  

**Unresolved Cases:**  
- Whether missing components (e.g., skipping `layout`) would invalidate the workflow.  
- Whether the sequence could be reordered while maintaining dependencies (e.g., `layout` before `pdf`).  

**Applicability:**  
This skill applies to work orders requiring `export_ready` as the final output, assuming component dependencies are linear and prerequisites must be installed in the observed order.
</trajectory_skill>

<trajectory_skill id="CU02-R02">


### Provisional Skill: Export Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing `install_export` requires prerequisite components to be installed first. Missing prerequisites cause irreversible failure (e.g., `candidate_void`).  
- **Prerequisite Identification:** The failure in `install_export` (step 4) indicates a missing dependency, but the specific component(s) are not explicitly stated in the trajectory.  
- **Resource Management:** Installing components like `glyph_ready` or `raster_ready` does not satisfy the dependency for `export_ready`, as evidenced by the failed attempt.  

**Observations:**  
- The trajectory confirms that `install_export` fails when prerequisites are unmet (e.g., `missing_processing_prerequisite`).  
- `runtime_ready` (from starting stock) and `glyph_ready`, `raster_ready` (installed steps 1–3) are present but insufficient for `export_ready`.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisite for `install_export` (e.g., `layout_ready`, `pdf_ready`, or others) is unknown.  
- **Rule Exclusion:** The failure rules out that `glyph_ready` or `raster_ready` alone satisfy the dependency for `export_ready`.  

**Alternative Explanations:**  
- The dependency might involve a combination of components (e.g., `layout_ready` and `font_ready`).  
- The prerequisite could be an implicit system requirement not listed in the tools (e.g., a base component not explicitly installed).  

**Applicability:** This skill applies to workflows requiring `export_ready`, emphasizing the need to verify dependencies before installation.
</trajectory_skill>

<trajectory_skill id="CU02-R03">


### Provisional Skill: Font Installation Sequence  
**Supported Rules:**  
- **Install prerequisites before required_output:** Installing `runtime_ready` and `glyph_ready` before `font_ready` enables successful submission.  
- **Independent installations may be reordered:** The trajectory demonstrates that installing non-essential components (e.g., `runtime`, `glyph`) first does not invalidate the workflow, as long as the required output (`font_ready`) is ultimately installed.  

**Observations Establish:**  
- The sequence `install_runtime → install_glyph → install_font → submit_installation` achieves the goal (`font_ready` is available and submission is accepted).  
- No irreversible failures occurred, and all steps adhered to resource constraints (work units, calls).  

**Unresolved Cases:**  
- **Prerequisite dependency:** The evidence does not confirm whether `runtime` or `glyph` are strictly required for `font_ready`. Their installation may be coincidental or part of an untested workflow.  
- **Alternative paths:** Other installation orders (e.g., installing `font` directly) could also succeed, but this trajectory does not validate or rule out such possibilities.  

**Caveats:**  
- A single successful episode cannot establish universal rules (e.g., "always install X before Y").  
- The workflow assumes `font_ready` is the sole required output; additional dependencies may exist in other contexts.
</trajectory_skill>

<trajectory_skill id="CU02-R04">


### Skill: Font Installation and Submission Protocol  
**Supported Rules:**  
1. **Install Required Component First:** Install the `font_ready` component directly if it is the sole required output, as it is explicitly listed in the task.  
2. **Submit Immediately After Completion:** Once the required output (`font_ready`) is achieved, use `submit_installation` to finalize the task. Delaying submission may result in failure due to unmet prerequisites (e.g., missing dependencies for subsequent steps).  
3. **Avoid Unnecessary Installations:** Installing unrelated components (e.g., `pdf_ready`, `text_ready`) risks voiding the image if their prerequisites are unmet, as seen in the trajectory.  

**Applicability:**  
- Valid for tasks where the required output is a single component (e.g., `font_ready`).  
- Applicable when starting_stock includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- The trajectory’s failure may stem from an untested assumption that `submit_installation` requires additional prerequisites (e.g., all components in `available_outputs` must be installed). However, the task explicitly required only `font_ready`, so submission should suffice.  

**Evidence Rules Out:**  
- Installing non-essential components (e.g., `pdf_ready`) after the required output is complete can trigger irreversible failures.  

**Preserved Alternatives:**  
- The task might have succeeded if `submit_installation` was called immediately after `install_font`, bypassing unnecessary steps.  
- The failure could also result from a system-specific prerequisite for submission not documented in the context.
</trajectory_skill>

<trajectory_skill id="CU02-R05">


### Provisional Skill: Runtime Installation as a Precedent for Glyph Readiness  
**Supported Rules**:  
1. **Runtime Installation First**: Installing the `install_runtime` tool before `install_glyph` is a valid sequence in this instance, as it was part of the successful trajectory. This does not establish a universal dependency but indicates a possible order that worked here.  
2. **Minimal Component Installation**: Only required components (e.g., `glyph_ready`) are installed, with no unnecessary steps. Reusing supplied outputs (e.g., `runtime_ready`) avoids voiding the image.  
3. **Submission Condition**: `submit_installation` is valid when all required outputs (e.g., `glyph_ready`) are available, as confirmed by `inspect`.  

**Unresolved Cases**:  
- **Dependency Uncertainty**: The trajectory does not explicitly confirm whether `runtime_ready` is a prerequisite for `glyph_ready`. The success of the sequence could reflect either a dependency or coincidental order.  
- **Alternative Paths**: Other installation sequences (e.g., installing `glyph_ready` directly without `runtime_ready`) might also work, but this example does not test those possibilities.  

**Observations**:  
- The successful path included `install_runtime` → `install_glyph` → `submit_installation`, with no irreversible failures.  
- The `inspect` step confirmed `runtime_ready` was available before installing `glyph_ready`, but no rule explicitly links these components.  

**Caveats**:  
- A single example cannot confirm or deny dependencies. Other trajectories might fail or succeed with different orders.  
- The `starting_stock` lacked components, so all installations were necessary, but the sequence of tools (e.g., Runtime first) remains unproven as a universal rule.
</trajectory_skill>

<trajectory_skill id="CU02-R06">


### Provisional Skill: Glyph Installation Dependency and Preview Failure Analysis

**Supported Rules:**  
1. **Glyph Installation**: Installing `glyph_ready` is feasible when `runtime_ready` is already present in the starting stock. This aligns with the observed success of `install_glyph` in step 1, which produced `glyph_ready` without prerequisite failures.  
2. **Preview Prerequisite Failure**: The failure of `install_preview` (step 5) indicates a missing processing prerequisite, likely tied to unmet dependencies (e.g., `layout_ready`, `text_ready`, or other components not explicitly listed in the trajectory). This rules out the possibility of installing `preview_ready` in this instance without additional steps.  

**Applicability:**  
- **Glyph Installation**: Valid for work orders requiring `glyph_ready` with `runtime_ready` pre-installed.  
- **Preview Installation**: Requires unobserved prerequisites (e.g., `layout_ready` or `pdf_ready`) not addressed in this trajectory.  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains unspecified, leaving alternative explanations (e.g., missing `layout_ready`, insufficient work units, or unlisted dependencies).  
- The failure does not definitively rule out Preview installation in other contexts where prerequisites are met.  

**Caveats:**  
- A single example (this trajectory) cannot establish universal rules. For instance, `preview_ready` might succeed in other cases with different starting stocks or resource allocations.  
- The trajectory’s outcome (`missing_processing_prerequisite`) does not invalidate the possibility of independent installations (e.g., `font_ready` or `text_ready`) being added without affecting Preview.  

**Observation Summary:**  
- `glyph_ready` was successfully installed via `install_glyph` with `runtime_ready` present.  
- `install_preview` failed due to unmet prerequisites, highlighting potential dependency gaps.  
- Independent installations (e.g., `font_ready`, `text_ready`) proceeded without conflicts.
</trajectory_skill>

<trajectory_skill id="CU02-R07">


### Provisional Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules:**  
1. **Prerequisite Chain:** To achieve `layout_ready`, install `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready` before `layout_ready`. This sequence aligns with observed success in the trajectory.  
2. **Dependency Enforcement:** Installing `layout_ready` without prior components (e.g., `text_ready`) risks voiding the image, as seen in the trajectory's irreversible failure prevention.  
3. **Submission Timing:** Submit only after all required outputs (`layout_ready`) are available, confirmed by the terminal `publication_accepted` status.  

**Applicability:**  
- Valid for work orders requiring `layout_ready` with supplier-locked components.  
- Assumes dependencies exist between `runtime`, `glyph`, `font`, `text`, and `layout` (e.g., `layout` depends on `text`, which depends on `font`, etc.).  

**Unresolved Cases:**  
- **Alternative Orders:** Could `layout_ready` be installed earlier if dependencies were met? The evidence does not test this, so it remains unproven.  
- **Component Redundancy:** Are `runtime` or `glyph` strictly necessary, or could their omission still satisfy the target? The trajectory’s success depends on their inclusion, but this is not universally validated.  

**Observations:**  
- The trajectory’s `process_score` increases incrementally with each installation, suggesting cumulative progress toward the goal.  
- The final `submit_installation` succeeds only after all required components are installed, confirming the sequence’s validity in this instance.  

**Caveats:**  
- This skill is provisional; other sequences might work if dependencies are explicitly satisfied.  
- A single success does not confirm universal rules (e.g., `layout_ready` might require additional components in other contexts).
</trajectory_skill>

<trajectory_skill id="CU02-R08">


### Skill: Layout Installation Dependency Management  
**Supported Rules**:  
- **Prerequisite Check**: Installing `layout_ready` requires `runtime_ready` (already supplied).  
- **Independent Installations**: Components like `font_ready`, `text_ready`, or `raster_ready` can be installed independently if their prerequisites are met.  
- **Submission Timing**: Submit only when **all required outputs** (e.g., `layout_ready`) are achieved and **no subsequent steps** introduce unmet dependencies.  

**Observations**:  
- `layout_ready` was successfully installed (step 4) with `runtime_ready` present.  
- The task failed in step 6 due to a **missing prerequisite** for `preview_ready`, unrelated to `layout_ready`.  
- Installing non-essential components (e.g., `preview`) after completing the target output may void the image if dependencies are unmet.  

**Unresolved Cases**:  
- The failure in step 6 could stem from untested prerequisites for `preview_ready` (e.g., `raster_ready` or `font_ready` not being fully validated).  
- A single successful installation of `layout_ready` does not guarantee task completion if additional steps are taken.  

**Preserved Alternatives**:  
- The task might have succeeded if submission was called immediately after step 4.  
- The `preview` failure may depend on unobserved interactions between `raster_ready` and `preview_ready`.  

**Applicability**: Valid for workflows requiring specific outputs (e.g., `layout_ready`) without dependent components.
</trajectory_skill>

<trajectory_skill id="CU02-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules:**  
1. **Dependency Order:** Install components in the sequence `runtime → glyph → font → text → layout → pdf` to ensure prerequisites are met before installing PDF. This order aligns with the observed success in the trajectory.  
2. **Submission Condition:** Submit only when `pdf_ready` is in `available_outputs` and all required outputs are fulfilled.  

**Applicability:**  
- Valid for work orders requiring `pdf_ready` as the final output, assuming component dependencies mirror the observed sequence.  
- Reusable for similar tasks with analogous dependency chains.  

**Unresolved Cases:**  
- **Alternative Orders:** Other installation sequences (e.g., omitting `runtime` or rearranging `font/text/layout`) might work if dependencies are explicitly satisfied, but this example does not test such possibilities.  
- **Irreversible Failures:** The trajectory shows no failures, so scenarios with missing prerequisites or resource exhaustion are untested.  

**Evidence Rules Out:**  
- Installing `pdf` before `runtime`, `font`, or `layout` would violate the observed dependency chain.  
- Submitting prematurely (before `pdf_ready`) would fail, as confirmed by the irreversible failure mechanism.  

**Preserved Alternatives:**  
- Independent installations (e.g., `preview` or `export`) may be added without disrupting the sequence, as they are not explicitly tied to the PDF workflow.  
- Work unit constraints (e.g., 11 units in this case) could affect the number of steps, but the trajectory’s success does not generalize to all resource configurations.
</trajectory_skill>

<trajectory_skill id="CU02-R10">


### Skill: PDF Installation Prerequisites  
**Supported Rules**:  
- **Dependency Check**: Installing `pdf_ready` requires prerequisite components (e.g., `layout_ready`, `text_ready`, or `font_ready`) to be installed first.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image and ends the order.  
- **Resource Management**: Work units are consumed per installation attempt; prioritize critical dependencies to avoid premature failure.  

**Applicability**:  
- Valid if `pdf_ready` installation fails due to unmet dependencies (e.g., missing `layout_ready` or `text_ready`).  
- Irrelevant if `pdf_ready` is installed without prerequisites, but this case rules out such a scenario.  

**Unresolved Cases**:  
- **Ambiguity in Prerequisites**: The trajectory does not specify which exact component(s) are required for `pdf_ready`. Alternative explanations include missing `layout`, `text`, or `font` components.  
- **Work Unit Limits**: The order ended with 8 work units remaining, suggesting resource constraints may have prevented installing prerequisites.  

**Observations**:  
- `install_pdf` failed with `missing_processing_prerequisite` after installing `glyph` and `raster` but not `layout`, `text`, or `font`.  
- `runtime_ready` was present from starting stock but insufficient for PDF installation.  

**Conclusion**:  
The failure confirms that `pdf_ready` cannot be installed without its prerequisites. Future tasks must verify dependencies (e.g., `layout_ready`, `text_ready`) before attempting `install_pdf`.
</trajectory_skill>

<trajectory_skill id="CU02-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness

**Supported Rules:**  
1. **Component Installation Order:** Install components in any order, provided the required output (`preview_ready`) is achieved before submission.  
2. **Prerequisite Independence:** Independent installations (e.g., `runtime`, `font`, `screen`) do not inherently depend on one another, as their installation sequence does not affect the final outcome in this case.  
3. **Submission Trigger:** Submit once `preview_ready` is present in `available_outputs`, regardless of other installed components.  

**Observations:**  
- The trajectory installs `preview_ready` as the final step, confirming it is the required output.  
- All intermediate installations (e.g., `runtime`, `font`, `screen`) are completed before `preview_ready`, but their inclusion does not appear to be strictly necessary for the task success.  
- The submission succeeds after `preview_ready` is available, validating that the required output is the sole criterion for completion.  

**Untested Possibility:**  
- Other workflows might require additional components (e.g., `layout`, `text`) for `preview_ready` in different contexts. This case does not confirm or deny such dependencies.  

**Evidence Rules Out:**  
- Installing redundant components (e.g., `runtime`, `font`) does not invalidate the task; the system accepts the submission regardless of extra installations.  
- No irreversible failures occurred, indicating no mandatory dependencies were violated.  

**Alternative Explanations:**  
- The task may implicitly require all components listed in `available_outputs` (e.g., `font_ready`, `screen_ready`) for a complete workstation, even though the required output is only `preview_ready`.  
- The order of installation might influence resource allocation (e.g., work units), but this is not explicitly tied to the success of the task in this instance.  

**Applicability:**  
This skill applies to tasks where the required output is explicitly defined (e.g., `preview_ready`), and the system accepts submissions once that output is present. It does not generalize to cases where dependencies or additional components are mandated.
</trajectory_skill>

<trajectory_skill id="CU02-R12">


### Provisional Skill: Preview Installation Dependency

**Supported Rules:**  
- **Preview Installation Prerequisite:** The `install_preview` tool requires at least one additional component (e.g., `layout_ready`, `text_ready`, or others) to be installed before execution. This is inferred from the failure of `install_preview` in the trajectory, which occurred despite prior installations of `font_ready`, `glyph_ready`, `text_ready`, and `runtime_ready`.  
- **Component Reuse:** Reuse existing outputs (e.g., `runtime_ready` from starting_stock) to avoid redundant installations.  

**Applicability:**  
- This rule applies when the target output is `preview_ready` and the trajectory includes an attempt to install `preview_ready` after installing `font`, `glyph`, and `text` components.  
- It is relevant in cases where the required output depends on untested prerequisites not explicitly listed in the tool descriptions.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisite for `preview_ready` (e.g., `layout_ready`, `pdf_ready`, or another component) is unknown. The failure could stem from a missing dependency not yet identified.  
- **Evidence Rules Out:** The trajectory confirms that installing `preview_ready` without additional components (beyond `font`, `glyph`, `text`, and `runtime`) results in a `missing_processing_prerequisite` error.  

**Preserved Alternatives:**  
- The failure might be due to a missing component (e.g., `layout_ready`) or an unlisted dependency (e.g., a system-level requirement).  
- The `install_preview` tool may require a specific sequence or combination of components not observed in this instance.  

**Action Guidance:**  
- Before attempting `install_preview`, verify the presence of all potential prerequisites (e.g., `layout_ready`, `text_ready`, or others) via `inspect`.  
- Avoid installing `preview_ready` unless the prerequisite is confirmed.  

This skill emphasizes the need to validate dependencies explicitly, as the current tool descriptions do not specify all required inputs for `preview_ready`.
</trajectory_skill>

<trajectory_skill id="CU02-R13">


### Provisional Skill: Component Installation Order and Dependency Validation  
**Supported Rules:**  
1. **Sequential Dependency Installation:** Components must be installed in an order that satisfies prerequisites for the required output (e.g., `print_ready` depends on `runtime_ready`, `glyph_ready`, and `raster_ready`).  
2. **Prerequisite Validation:** Installing a component requires that all its dependencies are already available in `available_outputs` to avoid voiding the image.  
3. **Submission Condition:** `submit_installation` is valid only when all required outputs (e.g., `print_ready`) are present in `available_outputs`.  

**Observed Validations:**  
- The trajectory demonstrates that installing `print_ready` after `runtime_ready`, `glyph_ready`, and `raster_ready` successfully satisfies the target output (`print_ready`).  
- Each installation step incrementally adds components to `available_outputs`, with no irreversible failures, confirming the validity of the sequence.  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out other installation sequences (e.g., installing `layout_ready` or `font_ready` before `raster_ready`) if they meet dependency requirements.  
- **Independent Installations:** The rules allow reordering independent components (e.g., `install_preview` or `install_text`), but this trajectory does not test such scenarios.  

**Caveat:** This example does not establish universal dependency rules. For instance, `print_ready` might not always require `raster_ready` in other contexts, but the observed steps validate this path as functional.
</trajectory_skill>

<trajectory_skill id="CU02-R14">


### Provisional Skill: Targeted Component Installation with Prerequisite Validation

**Supported Rules:**  
1. **Install Only Required Components:** Focus on installing components explicitly needed for the `required_output` (e.g., `print_ready`). Avoid installing unrelated components (e.g., `preview_ready`) unless explicitly required by dependencies.  
2. **Prerequisite Validation:** Ensure all prerequisites for a component are met before installation. Installing a component with missing prerequisites voids the image and ends the order.  
3. **Reuse Supplied Outputs:** Leverage `starting_stock` (e.g., `runtime_ready`) to avoid redundant installations.  

**Applicability:**  
- Valid for work orders where the `required_output` is explicitly defined (e.g., `print_ready`).  
- Applicable when `starting_stock` includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing intermediate components (e.g., `preview_ready`) indirectly enable the required output (e.g., `print_ready`)? The evidence does not confirm or refute this.  
- **Evidence Rules Out:** Installing `preview_ready` was unnecessary for the task, as the failure occurred during its installation, and the required output (`print_ready`) was never installed.  

**Observations:**  
- The trajectory installed `glyph`, `raster`, `font`, and `text` components, which were not prerequisites for `print_ready`.  
- The failed `preview` installation highlighted the risk of installing non-essential components, which may consume work units and obscure the path to the required output.  
- The absence of `print_ready` in the final available outputs directly caused the task failure.  

**Preserved Alternatives:**  
- The sequence of installing non-essential components (e.g., `glyph`, `raster`) might have been a distraction from the critical step of installing `print_ready`.  
- The failure to validate prerequisites for `preview` (e.g., missing dependencies) could have been avoided with prior inspection.  

**Recommendation:** Prioritize the required output (`print_ready`) directly, validate its prerequisites, and avoid installing components unrelated to the task.
</trajectory_skill>

<trajectory_skill id="CU02-R15">


### Skill: Sequential Component Installation for Raster Readiness  
**Supported Rules:**  
1. **Prerequisite Installation Order:** To achieve `raster_ready`, install `runtime_ready` and `glyph_ready` before `raster_ready`. This aligns with the observed trajectory where installing `install_runtime` (step 1) and `install_glyph` (step 2) enabled successful `install_raster` (step 3).  
2. **Independent Legal Installations:** Components like `runtime` and `glyph` can be installed in any order relative to each other, as their installation steps were executed sequentially without conflicts.  
3. **Submission Condition:** Once `raster_ready` is achieved, submission (`submit_installation`) is valid if all required outputs (here, only `raster_ready`) are present.  

**Unresolved Cases:**  
- **Alternative Dependencies:** The evidence does not confirm whether `runtime` or `glyph` are universally prerequisites for `raster`. Other workflows might require different components (e.g., `font_ready` or `layout_ready`) for `raster_ready`.  
- **Work Unit Constraints:** The trajectory used 3 work units (initial 11 → 8 remaining), but the optimal path (fewest calls) might vary based on resource availability.  

**Observations:**  
- The trajectory validated that installing `runtime` and `glyph` first avoids voiding the image, as installing `raster` without prior steps would have failed.  
- The submission succeeded only after all required outputs were explicitly installed, confirming that partial installations (e.g., `runtime_ready` alone) are insufficient.  

**Note:** This skill applies to the specific case of `raster_ready` in the given context. Generalization to other components requires further testing.
</trajectory_skill>

<trajectory_skill id="CU02-R16">


### Provisional Skill: Prioritize Required Output and Validate Dependencies  
**Supported Rules:**  
1. **Install the required output first** (e.g., `raster_ready`) if it is not already present in `starting_stock`.  
2. **Check dependencies** before installing components: If an installation fails due to a missing prerequisite, re-evaluate the sequence to ensure all prerequisites for the required output are met.  
3. **Avoid installing unrelated components** (e.g., `print_ready`) when the required output (e.g., `raster_ready`) is unmet, as this may waste work units and void the image.  

**Observations Established:**  
- The trajectory failed because `install_print` triggered a `missing_processing_prerequisite`, likely due to unmet dependencies (e.g., `raster_ready` or other components).  
- `raster_ready` was never installed, despite being the required output.  
- The sequence installed non-essential components (`glyph`, `font`, `text`, `layout`, `screen`) before addressing the required output, leading to inefficiency and failure.  

**Untested Possibility vs. Ruled Out Cases:**  
- **Untested:** Installing `raster_ready` first might have resolved dependencies for subsequent steps (e.g., `print_ready` or others).  
- **Ruled Out:** The attempt to install `print_ready` was invalid due to unmet prerequisites, confirming that components must be installed in dependency-respecting order.  

**Alternative Explanations:**  
- The failure could stem from `raster_ready` having unmet prerequisites (e.g., `layout_ready` or `screen_ready`), which were not validated before installation.  
- The order of installing non-essential components may have inadvertently invalidated the image, as installation is single-use.  

**Key Takeaway:** Always verify prerequisites for the required output before installing other components. Prioritize the target output to avoid voiding the image and wasting resources.
</trajectory_skill>

<trajectory_skill id="CU02-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install components in the sequence `Runtime → Glyph → Font → Text → Layout → Screen` to ensure prerequisites are met before final submission. This order aligns with the observed trajectory where each step added a new output without conflicts.  
2. **Single-Use Installation**: Avoid reinstalling components or installing missing prerequisites, as this voids the image. The trajectory avoided this by installing only missing components (e.g., `runtime_ready` was not pre-existing).  
3. **Submission Condition**: Submit only when `screen_ready` is available, confirmed by the terminal observation of `publication_accepted`.  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out other valid installation orders (e.g., installing `Layout` before `Text`). Independent installations may be reordered, but this trajectory’s success does not confirm or deny such alternatives.  
- **Prerequisite Implicitness**: The trajectory assumes `Screen` depends on prior components (e.g., `Layout`, `Text`), but the rules do not explicitly state these dependencies.  

**Observations**:  
- The trajectory successfully installed all components sequentially, with each step adding a new output to `available_outputs`.  
- No irreversible failures occurred, and submission was accepted, validating the sequence.  
- The starting stock had no pre-installed components, ensuring all installations were necessary.  

**Caveats**:  
- A single successful trajectory cannot establish universal rules (e.g., `Runtime` may not always be a prerequisite).  
- Work units and calls were managed without depletion, but resource constraints could invalidate other sequences.
</trajectory_skill>

<trajectory_skill id="CU02-R18">


### Provisional Skill: Screen Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing `screen_ready` requires prior installation of components listed in `episode_completed_operations` (e.g., `glyph_ready`, `raster_ready`, `runtime_ready`) and possibly others not explicitly observed.  
- **Voidance Rule:** Attempting to install `screen_ready` without satisfying all prerequisites voids the candidate image and terminates the order.  

**Applicability:**  
- Applies when `screen_ready` is the required output and prior installations (e.g., `glyph`, `raster`, `runtime`) are present but incomplete.  
- Validates that missing prerequisites (e.g., `layout`, `text`, or unobserved components) directly cause failure.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact missing prerequisite for `screen_ready` (e.g., `layout`, `text`, or another uninstalled component) remains undetermined.  
- **Alternative Explanation:** The failure could stem from resource exhaustion (e.g., work units) or an unlisted dependency, not just missing components.  

**Observations:**  
- `install_screen` failed with `missing_processing_prerequisite` after `glyph` and `raster` were installed, indicating dependencies beyond the observed outputs.  
- `runtime_ready` (from starting stock) and `glyph_ready`, `raster_ready` (installed) were available but insufficient for `screen_ready`.  

**Note:** This case does not establish an "always" or "never" rule for `screen_ready` dependencies.
</trajectory_skill>

<trajectory_skill id="CU02-R19">


### Provisional Skill: Text Installation Sequence  
**Supported Rules:**  
- To achieve `text_ready`, install `runtime`, `glyph`, `font`, and `text` in sequence.  
- Each installation step must be performed before the next, as missing prerequisites void the image.  
- Submit only when all required outputs (`text_ready`) are available.  

**Applicability:**  
This sequence is valid for work orders requiring `text_ready` where starting_stock is empty. It aligns with the observed trajectory where installing `runtime`, `glyph`, `font`, and `text` sequentially enabled submission.  

**Unresolved Cases:**  
- **Alternative Order:** The evidence does not rule out other installation orders (e.g., installing `font` before `glyph`).  
- **Dependency Scope:** The observed steps do not confirm whether `runtime`, `glyph`, or `font` are strictly required for `text_ready` or were coincidental.  
- **Generalization:** This sequence may not apply to work orders with non-empty starting_stock or different required outputs.  

**Observations:**  
- `text_ready` was achieved after installing `runtime`, `glyph`, `font`, and `text` in that order.  
- No irreversible failures occurred, and submission was accepted.  
- The trajectory demonstrates that installing components in this sequence avoids voiding the image.  

**Note:** This skill is provisional and applies only to the specific conditions of the observed case. Alternative explanations remain possible.
</trajectory_skill>

<trajectory_skill id="CU02-R20">


### Provisional Skill: Text Installation Dependency Chain  
**Supported Rules:**  
1. **Required Components for `text_ready`:** Install `glyph`, `font`, and `text` in sequence. Each depends on prior components (e.g., `font` requires `glyph`, `text` requires `font`).  
2. **Prerequisite Validation:** Installing a component not required for the target output (e.g., `screen`) voids the image, terminating the order.  
3. **Resource Management:** Each installation consumes 1 work unit; ensure sufficient units (starting at 11, ending at 8 in the trajectory).  

**Observations:**  
- The trajectory successfully installs `glyph`, `font`, and `text`, achieving `text_ready` with 8 work units remaining.  
- Attempting to install `screen` (unrelated to `text_ready`) triggered a `candidate_void` failure, confirming that non-essential components disrupt the workflow.  

**Unresolved Cases:**  
- **Order of Non-Required Components:** If `screen` or other components were needed, their dependencies (e.g., `layout`, `preview`) might affect success.  
- **Work Unit Limits:** The trajectory used 3 units (11 → 8), leaving 3 units for potential retries or additional steps.  

**Alternative Explanations:**  
- The failure might stem from a missing prerequisite for `screen` (e.g., `layout` or `raster`), not the installation itself.  
- The `text_ready` dependency chain could require additional components (e.g., `runtime`), though `runtime_ready` was already in starting stock.  

**Applicability:** This skill applies to work orders requiring `text_ready` with a starting stock containing `runtime_ready`. Avoid installing unrelated components to prevent premature termination.
</trajectory_skill>