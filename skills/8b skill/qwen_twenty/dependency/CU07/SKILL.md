<trajectory_skill id="CU07-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness

**Supported Rules:**  
1. **Component Dependencies:** Install components in a specific sequence (glyph → font → text → layout → raster → pdf → export) to ensure the export_ready output is achievable. This sequence may implicitly satisfy dependencies not explicitly stated in tool descriptions.  
2. **Prerequisite Validation:** Verify that all components listed in `available_outputs` after each installation step are necessary for the final required output (`export_ready`). This includes components like `font_ready`, `text_ready`, etc., even if their direct role in export is unproven.  
3. **Work Unit Management:** Prioritize installations that consume fewer work units (e.g., early steps reduce `work_units` gradually, preserving resources for later steps).  

**Observations:**  
- The trajectory successfully installs all components before `export_ready`, suggesting an untested dependency chain where export requires prior installations.  
- The `starting_stock` includes `runtime_ready`, but no other components, implying that the trajectory’s steps add all necessary prerequisites for export.  
- The final submission succeeds, validating the sequence but not confirming it as a universal rule.  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The tools do not explicitly state dependencies between components, making the sequence an untested hypothesis.  
- **Redundancy Risk:** Installing non-essential components (e.g., `font_ready`, `raster_ready`) may be unnecessary, but the outcome does not rule this out.  
- **Alternative Orders:** Independent installations could be reordered (per common instructions), but the trajectory’s success does not confirm this.  

**Conclusion:**  
The observed sequence aligns with the successful outcome, but it cannot establish a universal rule. Future tasks must test whether alternative orders or fewer components suffice.
</trajectory_skill>

<trajectory_skill id="CU07-R02">


### Provisional Skill: Export Installation Dependency  
**Supported Rule**: Installing the `export_ready` component requires prerequisite components to be installed first.  
**Applicability**: This rule applies when attempting to install `export_ready` in a work order where the target output is `export_ready`.  
**Observed Evidence**:  
- The `install_export` step failed with a `missing_processing_prerequisite` error, indicating a prerequisite was unmet.  
- Prior steps installed `font_ready`, `text_ready`, and reused `glyph_ready`/`runtime_ready` from starting stock, but no other components (e.g., `layout_ready`, `pdf_ready`, or `raster_ready`) were installed.  
- The failure rules out the possibility of installing `export_ready` without its prerequisites being fulfilled.  

**Unresolved Cases**:  
- The specific missing prerequisite (e.g., `layout_ready` or `pdf_ready`) cannot be determined from this single example.  
- Alternative explanations: The failure could stem from any uninstalled component required by `export_ready`, as dependencies are not explicitly defined in the context.  

**Action Guidance**:  
- Inspect available outputs before installing `export_ready` to ensure all prerequisites are met.  
- Reorder installations to address missing dependencies if the target output requires them.  
- Avoid installing `export_ready` if prerequisites are incomplete, as this voids the image and ends the order.  

**Note**: This skill does not establish an absolute rule but highlights the observed pattern of prerequisite failure in this case.
</trajectory_skill>

<trajectory_skill id="CU07-R03">


### Provisional Skill: Font Installation as Direct Path to Required Output  
**Supported Rules:**  
- **Install only the missing components needed for `required_output`** (i.e., `font_ready`).  
- **Installation order is flexible** if independent components are legal (e.g., `runtime_ready` or `glyph_ready` can be installed before `font_ready`).  
- **Submission is valid** when all requested outputs (e.g., `font_ready`) are present, regardless of other installed components.  

**Observations Establish:**  
- The trajectory successfully achieved `font_ready` by installing `install_font` after `install_runtime` and `install_glyph`, with no irreversible failures.  
- The `submit_installation` step was accepted, confirming that `font_ready` alone satisfies the task’s requirement.  

**Untested Possibility:**  
- Could `font_ready` be achieved without installing `runtime_ready` or `glyph_ready`? The evidence does not rule this out, as the trajectory’s success does not confirm prerequisite dependencies.  

**Ruled Out:**  
- Installing redundant components (e.g., `runtime_ready` or `glyph_ready`) does not invalidate the task’s completion. The submission accepted the image with `font_ready` as the sole required output.  

**Alternative Explanations Preserved:**  
- The sequence of installations (`runtime → glyph → font`) may reflect a workflow rule or system dependency not explicitly stated in the context.  
- The `process_score` (0.25 → 0.75 → 1.0) suggests incremental progress, but the exact relationship between steps remains unverified.
</trajectory_skill>

<trajectory_skill id="CU07-R04">


### Provisional Skill: Font Installation Dependency Chain  
**Supported Rules**:  
1. **Prerequisite Order**: Installing `font_ready` requires prior installation of `glyph_ready` and `text_ready` (observed in steps 1–3).  
2. **Independent Installations**: Components like `runtime_ready` (supplied) and `glyph_ready`/`text_ready` (installed) can be reused without dependency conflicts.  
3. **Void Risk**: Installing non-required components (e.g., `pdf_ready` in step 4) risks voiding the image if prerequisites are unmet, as evidenced by the irreversible failure.  

**Applicability**:  
- Applies to work orders requiring `font_ready` with starting stock containing `runtime_ready`.  
- Valid for sequences where `glyph_ready` and `text_ready` are installed before `font_ready`.  

**Unresolved Cases**:  
- **Alternative Explanation**: The `pdf_ready` failure might stem from resource exhaustion (work units) rather than missing prerequisites. However, the trajectory’s outcome explicitly cites "missing_processing_prerequisite," ruling out resource depletion as the cause.  
- **Untested Possibility**: Installing `pdf_ready` could be valid in scenarios with additional prerequisites (e.g., `layout_ready` or `raster_ready`), but this case invalidates its use without such dependencies.  

**Note**: This skill does not guarantee success in all contexts, as dependencies may vary across work orders.
</trajectory_skill>

<trajectory_skill id="CU07-R05">


### Provisional Skill: Dependency Precedence for Glyph Installation  
**Supported Rule**: Install the `Runtime` component before `Glyph` to satisfy implicit prerequisites, as demonstrated in this case.  
**Applicability**: This sequence (Runtime → Glyph) was necessary for successful submission, but the explicit dependency is not stated in the task description. The evidence rules out installing `Glyph` without `Runtime` in this instance.  
**Unresolved Cases**:  
- **Alternative Explanation**: The `Runtime` installation might not be a universal prerequisite for `Glyph`; this trajectory could reflect a unique system state or untested interaction.  
- **Unproven Possibility**: Other components (e.g., `Font`, `Text`) might also require `Runtime` in different scenarios, but this remains unverified.  
**Observation**: The trajectory confirms that `Runtime` installation precedes `Glyph` and enables submission, but does not establish a general rule. Independent installations (e.g., `Font`, `Preview`) may or may not require `Runtime` depending on context.  

**Caveat**: This skill is derived from a single successful example and cannot be generalized to all cases. Further testing is required to validate dependencies across different work orders.
</trajectory_skill>

<trajectory_skill id="CU07-R06">


### Provisional Skill: Glyph Installation Feasibility  
**Supported Rules:**  
1. **Glyph Installation Dependency:** Installing `glyph_ready` requires `runtime_ready` (already supplied in starting_stock). This is confirmed by the successful installation of `glyph_ready` in step 1 without additional prerequisites.  
2. **Independent Installations:** Components like `font_ready`, `text_ready`, and `layout_ready` can be installed sequentially after `glyph_ready` without dependency conflicts, as observed in steps 2–4.  
3. **Preview Failure Prerequisite:** The failure of `install_preview` in step 5 (due to `missing_processing_prerequisite`) rules out the possibility of installing `preview_ready` without an unobserved dependency (e.g., a missing component or resource).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains unidentified. While `runtime_ready` and other components were present, the failure suggests an unlisted dependency or a resource constraint (e.g., work units).  
- The sequence of installing `font`, `text`, and `layout` before `preview` does not guarantee success, as the failure occurred despite these components being installed.  

**Alternative Explanations:**  
- The `preview_ready` installation might require a component not included in the available tools (e.g., `install_preview` depends on an external resource).  
- The failure could be tied to work unit limits (e.g., `preview_install` consumes a unit, reducing remaining calls).  

**Applicability:** This skill applies to work orders requiring `glyph_ready` with `runtime_ready` pre-installed. It does not establish a general rule for `preview_ready` installations but highlights the need to verify prerequisites for components with undefined dependencies.
</trajectory_skill>

<trajectory_skill id="CU07-R07">


### Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules:**  
1. **Dependency Order:** Install components in the sequence `Runtime → Glyph → Font → Text → Layout` to ensure prerequisites are met before final submission. This order aligns with the observed trajectory where each step incrementally adds required outputs without voiding the image.  
2. **Prerequisite Validation:** Install only missing components (e.g., `layout_ready` is installed last, as it depends on prior components like `text_ready` and `font_ready`). Reuse supplied outputs (e.g., `runtime_ready` is used as a prerequisite for subsequent steps).  
3. **Submission Condition:** Submit only when all required outputs (e.g., `layout_ready`) are explicitly listed in `available_outputs`.  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out other installation sequences (e.g., installing `Layout` earlier). However, the observed success depends on the specific order used here.  
- **Resource Constraints:** The trajectory used 5 work units (initial 11 → final 6), but the impact of resource allocation on success remains untested.  

**Observations:**  
- The trajectory avoids irreversible failures by installing components incrementally, ensuring no prerequisites are missing.  
- `layout_ready` was only installed after `text_ready`, `font_ready`, and `runtime_ready`, suggesting implicit dependencies.  
- Submission succeeded only after all required outputs were explicitly available, confirming the necessity of final validation.  

**Caveats:**  
- This sequence works for the given task but does not guarantee success in all scenarios. Other orders may or may not function equivalently.  
- The absence of explicit dependency rules in the context means alternative explanations (e.g., parallel installations) remain possible but untested.
</trajectory_skill>

<trajectory_skill id="CU07-R08">


### Skill: Layout Installation and Export Prerequisite Analysis

**Supported Rules:**  
1. **Required Output Priority:** Install only components necessary for the required output (`layout_ready`). Extra installations (e.g., `export`, `screen`) may introduce dependencies not aligned with the task goal.  
2. **Prerequisite Enforcement:** Installing a component (e.g., `export`) fails if its prerequisites are unmet, even if the required output (`layout_ready`) is already achieved.  
3. **Single-Use Constraint:** Installing a component that is already ready or lacks prerequisites voids the image, ending the order.  

**Observations:**  
- The trajectory successfully achieved `layout_ready` (step 4) but failed during `install_export` (step 6) due to a "missing_processing_prerequisite" error.  
- The `export` installation was unnecessary for the task, as the required output was already fulfilled.  
- The failure rules out the possibility of installing `export` without its prerequisites, but does not confirm or deny the specific missing prerequisite (e.g., a dependency not listed in the available outputs).  

**Unresolved Cases:**  
- The exact prerequisite for `export` remains untested. It could depend on an unlisted component or a sequence of steps not captured in the trajectory.  
- Installing `screen` (step 5) was unnecessary for the task and may have indirectly contributed to resource allocation constraints (e.g., work units).  

**Alternative Explanations:**  
- The `export` failure might stem from a missing component (e.g., `pdf_ready` or `raster_ready`) not explicitly listed in the available outputs.  
- The error could result from a system-wide prerequisite (e.g., insufficient work units or a locked resource) rather than a direct dependency.  

**Conclusion:**  
The task’s required output (`layout_ready`) was achieved, but the attempt to install `export` failed due to unmet prerequisites. This highlights the need to strictly adhere to required outputs and avoid unnecessary installations that may introduce untested dependencies.
</trajectory_skill>

<trajectory_skill id="CU07-R09">


### Provisional Skill: PDF Installation Sequence and Dependencies

**Supported Rules:**  
1. **Required Output Dependency:** The `pdf_ready` output must be installed **after** all prerequisite components (e.g., `runtime_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, and `glyph_ready`) to ensure compatibility and completeness.  
2. **Installation Order Flexibility:** Independent components (e.g., `runtime`, `font`, `glyph`, `text`, `layout`, `raster`) can be installed in any order, as long as the final `pdf_ready` is installed **before submission**.  
3. **Submission Condition:** Submit only when `pdf_ready` is available in `available_outputs` and no prerequisites are missing.  

**Observations Establish:**  
- The trajectory demonstrates that installing `pdf_ready` after other components (e.g., `raster`, `layout`, `text`) successfully completes the task.  
- The `pdf_ready` installation did not fail, implying no explicit dependency on prior steps in this case.  

**Untested Possibility:**  
- Installing `pdf_ready` **before** other components (e.g., `runtime`, `font`) might still work if dependencies are implicit or unobserved.  

**Evidence Rules Out:**  
- Installing `pdf_ready` **without** prerequisite components (e.g., missing `runtime_ready`) would void the image, as per the "single-use" rule.  

**Alternative Explanations:**  
- The sequence in the trajectory may not reflect universal dependencies; other valid orders could exist.  
- The success of `pdf_ready` installation might depend on unobserved system rules (e.g., internal component interactions).  

**Applicability:**  
This skill applies to tasks requiring `pdf_ready` as the final output, but assumes no explicit dependencies between components. Adjust installation order based on observed outcomes or additional constraints.
</trajectory_skill>

<trajectory_skill id="CU07-R10">


### Skill: Dependency Management for PDF Installation  
**Supported Rules:**  
- **Prerequisite Check:** Install PDF (`install_pdf`) only after ensuring all required components (e.g., `layout_ready`, `text_ready`, or others) are installed.  
- **Order Sensitivity:** Installation order matters; missing prerequisites (e.g., `layout_ready`) invalidate the image and terminate the task.  
- **Reuse Supplies:** Leverage existing components like `runtime_ready` from `starting_stock` but verify if they suffice for downstream dependencies.  

**Applicability:**  
- Valid for tasks requiring `pdf_ready` as the final output.  
- Applicable when `install_pdf` fails due to unmet prerequisites, as observed in the trajectory.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact missing prerequisite for `install_pdf` (e.g., `layout_ready`, `text_ready`, or another component) remains undetermined.  
- **Evidence Rules Out:** The failure was not due to `runtime_ready` (already present) or `font_ready/glyph_ready` (installed prior to the failed attempt).  

**Preserved Alternatives:**  
- The task might succeed if `layout_ready` or `text_ready` is installed before `install_pdf`.  
- The failure could also stem from an unlisted dependency or a prerequisite not explicitly tied to the listed tools.  

**Observations:**  
- `install_pdf` failed at Step 4 with `missing_processing_prerequisite`, despite `runtime_ready`, `font_ready`, and `glyph_ready` being available.  
- The trajectory demonstrates that incomplete dependency chains invalidate the image, necessitating reordering or additional installations.
</trajectory_skill>

<trajectory_skill id="CU07-R11">


### Provisional Skill: **Preview Installation Dependency Chain**  
**Supported Rules**:  
1. **Component Order**: To achieve `preview_ready`, install prerequisite components (`runtime`, `glyph`, `font`, `text`, `layout`, `screen`) in any valid sequence that satisfies their dependencies, followed by `install_preview`.  
2. **Submission Trigger**: Submit only when `preview_ready` is available and all required outputs are met.  
3. **Single-Use Constraint**: Installing a component that is already ready or missing prerequisites voids the image, so ensure all dependencies are installed before proceeding.  

**Observations**:  
- The trajectory installs components sequentially, but the instructions allow reordering of independent installations.  
- `preview_ready` is only achievable after installing `screen_ready` (step 6) and other components, implying dependencies not explicitly listed in the tools.  
- The final submission succeeds when `preview_ready` is available, confirming it as the required output.  

**Unresolved Cases**:  
- **Dependency Scope**: The example assumes `preview_ready` depends on `screen_ready` and others, but the tools do not specify explicit dependencies. Alternative explanations (e.g., `preview_ready` requiring `layout_ready` alone) remain possible.  
- **Order Flexibility**: While the trajectory installs components in a fixed sequence, the rules permit reordering independent installations. The evidence does not confirm whether all components are strictly prerequisite for `preview_ready`.  

**Caveats**:  
- A single trajectory cannot establish universal rules (e.g., "always install `runtime` first").  
- The success of this instance does not rule out scenarios where `preview_ready` could be achieved with fewer components or a different order.
</trajectory_skill>

<trajectory_skill id="CU07-R12">


### Provisional Skill: Preview Installation Prerequisites  
**Supported Rules**:  
- **Dependency Rule**: Installing `preview_ready` requires unobserved prerequisites not fulfilled by `font_ready`, `glyph_ready`, `runtime_ready`, or `text_ready`.  
- **Prerequisite Failure**: The installation of `preview_ready` failed due to a missing processing prerequisite, confirmed by the `candidate_void` status.  
- **Component Sufficiency**: The observed components (`font`, `glyph`, `text`, `runtime`) are insufficient for `preview` installation, as evidenced by the irreversible failure.  

**Applicability**:  
This rule applies when attempting to install `preview_ready` without verifying additional dependencies. The failure in this case rules out the sufficiency of the installed components for the `preview` task.  

**Unresolved Cases**:  
- **Untested Possibility**: The missing prerequisite could be a component not listed in the available_outputs (e.g., `layout`, `export`, or `raster`).  
- **Alternative Explanation**: The failure might stem from resource constraints (e.g., work units) or an unaccounted dependency chain.  

**Observations**:  
- The trajectory demonstrates that installing `preview_ready` without fulfilling its prerequisites results in a voided candidate.  
- The available_outputs after step 3 did not include the necessary components for `preview`, confirming the failure was due to unmet dependencies.  

**Note**: This skill does not establish an "always" rule but highlights the necessity of verifying prerequisites before installing `preview_ready`.
</trajectory_skill>

<trajectory_skill id="CU07-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness  
**Supported Rules:**  
1. **Dependency Chain:** To achieve `print_ready`, install components in the order: `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, and finally `print`. This sequence ensures all prerequisites for `print_ready` are met.  
2. **Single-Use Installation:** Installing a component that is already ready or missing prerequisites voids the image. Thus, each step must confirm the component is uninstalled and prerequisites are fulfilled.  
3. **Resource Management:** Each installation consumes one work unit. Start with sufficient units (e.g., 11) to avoid premature exhaustion.  

**Observations:**  
- The trajectory successfully installs all components sequentially, with each step adding a new output to `available_outputs`.  
- `print_ready` is achieved only after installing `raster`, implying dependencies on earlier components.  
- Submission succeeds when all required outputs (including non-`print_ready` components) are installed, confirming the dependency chain.  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out other valid installation sequences (e.g., reordering `layout` and `raster`).  
- **Redundant Components:** The necessity of installing `runtime`, `glyph`, and `font` for `print_ready` is inferred but not explicitly stated in rules.  
- **Work Unit Limits:** The trajectory uses 7 work units (initial 11 → 4 remaining), but the impact of stricter limits (e.g., 5 units) on success is untested.  

**Caveats:**  
- This sequence is provisional; a single example cannot confirm it as the only valid path.  
- The `required_output` (`print_ready`) may implicitly depend on other components, but the rules do not explicitly define these dependencies.  
- Submitting with incomplete components (e.g., missing `layout`) would fail, as observed in the trajectory’s irreversible failure cases.
</trajectory_skill>

<trajectory_skill id="CU07-R14">


### Provisional Skill: Print Installation Prerequisites  
**Supported Rules:**  
- Install `print_ready` only after all its prerequisites are met.  
- Prerequisites for `print_ready` include components like `layout_ready`, `text_ready`, and possibly others not explicitly listed in the trajectory.  
- Installing a component with missing prerequisites voids the image and ends the order.  

**Observations:**  
- The trajectory failed at `install_print` due to a "missing_processing_prerequisite" error, indicating a dependency gap.  
- Available outputs before the failure included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready`.  
- The starting stock already had `runtime_ready`, but `install_runtime` was not executed.  

**Unresolved Cases:**  
- The exact missing prerequisite for `print_ready` is unspecified (e.g., `preview_ready`, `export_ready`, or an unlisted dependency).  
- The failure could stem from an untested possibility (e.g., `print_ready` requiring `preview_ready`) or a ruled-out case (e.g., missing `layout_ready`, though it was installed).  

**Alternative Explanations:**  
- The Print component might depend on a component not installed (e.g., `preview_ready` or `export_ready`).  
- The error could result from a prerequisite not explicitly listed in the tools (e.g., a system-level dependency).  

**Applicability:**  
This skill applies to workflows requiring `print_ready`, emphasizing the need to verify all dependencies before installation. The failure in this case highlights the risk of assuming prerequisites are met without explicit confirmation.
</trajectory_skill>

<trajectory_skill id="CU07-R15">


### Provisional Skill: Sequential Component Installation for Raster Readiness  
**Supported Rules:**  
1. **Component Dependency Order:** Install components in the sequence `runtime → glyph → font → text → layout → raster` to ensure prerequisite satisfaction and avoid voiding the image.  
2. **Independent Reordering:** Independent installations (e.g., `runtime`, `font`, `layout`) may be reordered, but the observed trajectory prioritizes foundational components (e.g., `runtime`, `glyph`) before specialized ones (`raster`).  
3. **Submission Condition:** Submit only after all required outputs (`raster_ready`) and dependent components are installed.  

**Observations:**  
- The trajectory successfully installs all components without voiding the image, confirming the sequence is valid for this instance.  
- Each step increases `available_outputs` and reduces `work_units`, aligning with the rule to install missing components.  
- The final submission achieves the target (`raster_ready`) with no irreversible failures.  

**Unresolved Cases:**  
- **Alternative Orders:** Other sequences (e.g., installing `raster` earlier) might work if dependencies are met, but this case does not test such possibilities.  
- **Dependency Scope:** The evidence does not clarify whether `raster` depends on `layout` or `text`, leaving alternative explanations about component relationships unresolved.  

**Caveats:**  
- This sequence is provisional and applies to the specific conditions of this instance. A single example cannot confirm universal rules (e.g., "always install `runtime` first").  
- The success of this trajectory does not rule out scenarios where dependencies or resource constraints alter the required order.
</trajectory_skill>

<trajectory_skill id="CU07-R16">


### Provisional Skill: Raster Installation Dependency and Prerequisite Validation

**Supported Rules:**  
1. **Required Output Priority**: The task's required output (`raster_ready`) must be explicitly installed, as its absence directly causes task failure.  
2. **Dependency Order**: Installing components in a sequence that avoids prerequisites being missing (e.g., `install_raster` must precede dependent components like `install_pdf`).  
3. **Single-Use Constraint**: Installing a component that is already present or installing with missing prerequisites voids the image, ending the order.  

**Applicability:**  
- This skill applies to work orders where the required output is a specific component (e.g., `raster_ready`) and dependencies must be validated before installation.  
- It is relevant when multiple components are installed sequentially, and a failure occurs due to an unmet prerequisite.  

**Unresolved Cases:**  
- **Untested Possibility**: The failure of `install_pdf` might have been caused by a prerequisite other than `raster_ready` (e.g., `layout_ready` or `text_ready`).  
- **Evidence Rules Out**: The absence of `raster_ready` in the final available outputs directly correlates with the task failure, as the required output was never installed.  

**Observations:**  
- The trajectory installed non-essential components (`glyph_ready`, `font_ready`, etc.) but omitted `raster_ready`, leading to task failure.  
- The `install_pdf` step failed due to a missing prerequisite, but this was secondary to the primary failure of not meeting the required output.  

**Preserved Alternatives:**  
- The sequence of installing non-essential components may have been suboptimal, but the task's failure was definitively tied to the absence of `raster_ready`.  
- The dependency graph between components (e.g., `pdf_ready` requiring `raster_ready`) remains unverified in this case.
</trajectory_skill>

<trajectory_skill id="CU07-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules:**  
1. **Dependency Order:** Install components in the sequence `runtime`, `glyph`, `font`, `text`, `layout`, `screen` before submission. This order aligns with the observed trajectory where each step progressively unlocks prerequisites for subsequent installations.  
2. **Minimal Installation:** Only install components explicitly required for `screen_ready`, avoiding unnecessary steps. The trajectory demonstrates installing exactly the components needed for the target output.  
3. **Resource Management:** Use remaining work units efficiently. The example used 6 work units (initial 11 → final 5), adhering to the constraint of minimizing calls.  

**Unresolved Cases:**  
- **Alternative Orders:** While the observed sequence succeeded, the common instructions permit reordering independent installations. Other sequences (e.g., installing `layout` before `text`) might also work if dependencies are met, but this requires further testing.  
- **Prerequisite Validation:** The trajectory assumes no hidden dependencies between components. If a component like `layout` depends on `text`, the observed order is valid, but this could vary across instances.  

**Evidence Rules Out:**  
- Installing `screen` without prior components (e.g., skipping `layout` or `font`) would fail, as the trajectory’s success depends on incremental installation of prerequisites.  

**Preserved Alternatives:**  
- The skill does not claim this order is the only valid one but highlights its efficacy in this case. Other sequences may be valid if they meet the same dependency and resource constraints.
</trajectory_skill>

<trajectory_skill id="CU07-R18">


### Skill: Screen Installation Prerequisites  
**Supported Rules:**  
- **Dependency Check:** Install `screen_ready` only after confirming all required components (e.g., `layout_ready`, `text_ready`, or others) are present in `available_outputs`.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image and ends the order.  
- **Resource Management:** Prioritize installing prerequisite components (e.g., `layout_ready`, `text_ready`) before attempting `screen_ready` to avoid irreversible failure.  

**Applicability:**  
This rule applies when the target is `screen_ready` and the starting stock includes `runtime_ready` but lacks other dependencies.  

**Unresolved Cases:**  
- The exact prerequisite for `screen_ready` (e.g., `layout_ready` or `text_ready`) is untested.  
- The failure in the trajectory could stem from multiple missing components, not just one.  

**Observations:**  
- The trajectory failed during `install_screen` due to a "missing_processing_prerequisite" error.  
- At the time of failure, `available_outputs` included `font_ready`, `glyph_ready`, and `runtime_ready`, but not `layout_ready` or `text_ready`.  
- The evidence rules out installing `screen_ready` without its dependencies, but does not confirm which specific components are required.  

**Preserved Alternatives:**  
- The missing prerequisite could be `layout_ready`, `text_ready`, or another component not listed in the trajectory.  
- The order of installing prerequisites (e.g., `layout` before `text`) may affect success.  

**Action Guidance:**  
Before installing `screen_ready`, inspect `available_outputs` to ensure all dependencies are met. If missing, install them first to avoid irreversible failure.
</trajectory_skill>

<trajectory_skill id="CU07-R19">


### Provisional Skill: Text Installation Sequence  
**Supported Rules:**  
1. **Dependency Order:** Install `runtime`, `glyph`, and `font` before `text` to ensure compatibility and readiness for the `text_ready` output. This sequence aligns with the observed trajectory where these components were installed prior to `text`.  
2. **Submission Condition:** Submit only after `text_ready` is explicitly produced, as the terminal step in the trajectory confirms acceptance upon submission.  

**Applicability:**  
- Valid for work orders requiring `text_ready` as the sole `required_output`.  
- Assumes no explicit dependency conflicts (e.g., `text` does not require additional components beyond `runtime`, `glyph`, and `font`).  

**Unresolved Cases:**  
- **Alternative Dependencies:** The trajectory does not confirm whether `runtime`, `glyph`, or `font` are strictly required for `text_ready`. Other sequences (e.g., installing `text` first) might also succeed, but this path was validated in the evidence.  
- **Work Unit Constraints:** The trajectory uses 4 work units (initial 11 → 7), leaving 4 unused. Other paths might require fewer or more units, but the evidence does not test this.  

**Evidence-Ruled Out:**  
- Installing `text` without prior `runtime`, `glyph`, or `font` would fail (per the single-use rule: installing with missing prerequisites voids the image).  
- Submitting before `text_ready` is produced would result in rejection (as seen in the terminal step’s `publication_accepted` status).  

**Preserved Alternatives:**  
- Other component orders (e.g., `font` → `runtime` → `glyph`) might also work, but this sequence is supported by the observed success.  
- The `required_output` could theoretically be achieved via a different toolset (e.g., `install_preview`), but the trajectory explicitly uses `install_text`.
</trajectory_skill>

<trajectory_skill id="CU07-R20">


### Skill: Text Installation Dependency Chain  
**Supported Rules**:  
1. **Dependency Order**: `font_ready` and `glyph_ready` must be installed before `text_ready` (observed in steps 1–3).  
2. **Prerequisite Enforcement**: Installing a component with missing prerequisites (e.g., `print` in step 4) voids the image and ends the order (confirmed by the irreversible failure).  
3. **Independent Installations**: Components like `print` are optional and unrelated to the target output (`text_ready`), but their installation risks voiding progress.  

**Applicability**:  
- Valid for workflows requiring `text_ready` as the sole output.  
- Applicable when starting stock includes `runtime_ready` (as in this case).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `print` be a prerequisite for `text` in alternate scenarios? The evidence rules this out here, but other workflows might differ.  
- **Alternative Explanation**: The failure in step 4 might stem from resource limits (e.g., work units) rather than prerequisites, though the observed outcome explicitly cites a missing prerequisite.  

**Key Observations**:  
- `text_ready` was achieved after `font` and `glyph` installations.  
- Attempting to install `print` post-`text` caused a void, highlighting the risk of unnecessary steps.  

**Action Guidance**:  
Install dependencies in the order `glyph → font → text` to ensure success. Avoid installing unrelated components unless explicitly required by the target output.
</trajectory_skill>