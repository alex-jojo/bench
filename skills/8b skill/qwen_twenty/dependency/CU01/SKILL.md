<trajectory_skill id="CU01-R01">


### Skill: Sequential Component Installation for Export Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install components in the sequence `runtime → glyph → font → text → layout → pdf → export` to ensure all prerequisites for `export_ready` are met. This order aligns with the trajectory’s success, where each step added a new output without voiding the image.  
2. **Prerequisite Validation**: Install only missing components; avoid redundant installations (e.g., `export` is installed last after all dependent components).  
3. **Submission Condition**: Submit only when `export_ready` and all required outputs are available, confirmed by `available_outputs` listing `export_ready`.  

**Applicability**:  
- Valid for work orders requiring `export_ready` as the final output.  
- Assumes no conflicting dependencies (e.g., `export` may implicitly depend on `pdf`, `layout`, or `text` as shown in the trajectory).  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out other valid orders (e.g., installing `layout` before `pdf` if dependencies allow).  
- **Prerequisite Overlaps**: The trajectory does not clarify if `runtime` or `glyph` are strictly required for `export`, though their installation succeeded without voiding the image.  

**Observations**:  
- The trajectory’s success confirms that the sequence installs components without voiding the image, but does not validate if deviations (e.g., skipping `font`) would fail.  
- `submit_installation` is valid only after `export_ready` is in `available_outputs`, as seen in step 8.  

**Note**: This skill is provisional and applies to the observed case. Other workflows may exist depending on hidden dependencies or resource constraints.
</trajectory_skill>

<trajectory_skill id="CU01-R02">


### Skill: Export Installation Prerequisites  
**Supported Rules:**  
- **Export requires Layout and Text components** to be installed prior to installation. This is inferred from the failure to install Export after only Glyph and Raster were installed, despite runtime_ready being available.  
- **Missing prerequisites void the installation attempt** (confirmed by the "candidate_void" status and "missing_processing_prerequisite" reason).  

**Applicability:**  
- Applicable when the target output is `export_ready` and the available outputs include `runtime_ready` but lack `layout_ready` or `text_ready`.  
- Valid for work orders where dependencies are not explicitly listed in starting_stock.  

**Unresolved Cases:**  
- **Alternative dependency chains**: The failure could also stem from untested prerequisites (e.g., Font or Preview). This example does not confirm or deny such possibilities.  
- **Order of installation**: The trajectory reordered installations (Glyph → Raster → Export), but dependencies might require a specific sequence.  

**Evidence Rules Out:**  
- Installing Export without `layout_ready` or `text_ready` results in a voided candidate.  
- Reusing supplied outputs (e.g., `runtime_ready`) alone is insufficient for Export installation.  

**Preserved Alternatives:**  
- The failure might depend on additional components (e.g., `font_ready` or `pdf_ready`) not tested in this case.  
- The prerequisite could be a combination of components not explicitly identified here.  

**Note:** This rule is provisional and derived from a single trajectory. It does not establish universal constraints.
</trajectory_skill>

<trajectory_skill id="CU01-R03">


### Provisional Skill: Font Installation Sequence and Dependencies

**Supported Rules:**  
- **Installation Order Flexibility:** Independent components (e.g., `runtime`, `glyph`, `font`) can be installed in any order, as the trajectory demonstrates a valid sequence (`runtime → glyph → font`) achieving the target `font_ready`.  
- **Prerequisite Validation:** The observed success does not confirm or deny dependencies between components. While `runtime` and `glyph` were installed before `font`, their installation might be coincidental or part of a broader workflow, not strictly required for `font_ready`.  
- **Submission Condition:** All required outputs (`font_ready`) must be present before submission. The trajectory confirms this by submitting after installing `font_ready`.  

**Unresolved Cases:**  
- **Dependency Uncertainty:** The evidence does not rule out the possibility that `runtime` or `glyph` are prerequisites for `font`. However, the trajectory’s success with an alternative order (e.g., `font` first) is untested.  
- **Alternative Paths:** Other installation sequences (e.g., `glyph → runtime → font`, `font → runtime → glyph`) may also work, but this instance only validates one path.  

**Observations:**  
- The trajectory successfully installs `runtime`, `glyph`, and `font` in sequence, leading to `font_ready` and submission acceptance.  
- No irreversible failures occurred, and the workflow adhered to resource constraints (e.g., work units, calls).  

**Caveats:**  
- A single example cannot establish universal rules (e.g., "runtime is always required").  
- The trajectory does not address edge cases (e.g., missing prerequisites, failed installations).  

This skill emphasizes observed validity while preserving alternative explanations for untested scenarios.
</trajectory_skill>

<trajectory_skill id="CU01-R04">


### Provisional Skill: **Install Required Components First, Avoid Unnecessary Dependencies**

**Supported Rules:**  
1. **Install Only Required Components:** The trajectory demonstrates that installing the required component (`font_ready`) directly achieves the task goal. Additional installations (e.g., `pdf_ready`) are unnecessary and risk voiding the image.  
2. **Dependency Prerequisite Check:** Installing a component (e.g., `pdf_ready`) fails if its prerequisites are unmet. The failure in Step 4 (`missing_processing_prerequisite`) confirms that `pdf_ready` depends on components not installed or available.  
3. **Single-Use Installation:** Installing a component that is already ready (e.g., `runtime_ready` in the starting stock) or installing with missing prerequisites (e.g., `pdf_ready` without prior dependencies) permanently voids the image.  

**Observed Validations:**  
- `font_ready` was successfully installed (Step 2) and remained available until submission.  
- `pdf_ready` installation failed due to unmet prerequisites, ruling out its necessity for the task.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `pdf_ready` be a dependency for an implicit downstream requirement (e.g., exporting or previewing)? The task’s explicit goal only required `font_ready`, so this remains unconfirmed.  
- **Alternative Explanation:** The failure might stem from a missing prerequisite (e.g., `layout_ready` or `export_ready`), but the trajectory does not confirm this.  

**Conclusion:**  
The trajectory establishes that installing the required component (`font_ready`) is sufficient for task success. Unnecessary installations (e.g., `pdf_ready`) risk failure, and dependencies must be validated before installation. This skill prioritizes minimal, required steps to avoid voiding the image.
</trajectory_skill>

<trajectory_skill id="CU01-R05">


### Provisional Skill: **Runtime Installation as a Prerequisite for Glyph Installation**

**Supported Rules:**  
- **Dependency Rule:** Installing the `Runtime` component (`runtime_ready`) is a prerequisite for successfully installing the `Glyph` component (`glyph_ready`). This is inferred from the observed sequence where `install_runtime` was executed before `install_glyph`, and the task succeeded.  
- **Single-Use Constraint:** Installing a component that is already ready voids the image. The trajectory shows that `runtime_ready` was not pre-existing in `starting_stock`, so its installation was necessary.  

**Applicability:**  
This rule applies to work orders requiring `glyph_ready` as a target output. It assumes that `Runtime` must be installed first, based on the observed successful sequence. However, this is a **provisional dependency** derived from a single example and may not generalize to all cases.  

**Unresolved Cases:**  
- **Alternative Explanation:** The order of `install_runtime` and `install_glyph` might have been arbitrary, and `Runtime` could be unrelated to `Glyph` installation. The evidence does not definitively rule out this possibility.  
- **Untested Possibility:** If `Runtime` is not installed, could `Glyph` still be installed? The trajectory does not include such a test case, so this remains unverified.  

**Observations:**  
- `install_runtime` produced `runtime_ready`, which was confirmed via `inspect`.  
- `install_glyph` succeeded only after `runtime_ready` was available.  
- Submission was accepted, validating the sequence.  

**Conclusion:**  
The evidence supports a dependency between `Runtime` and `Glyph` installation but does not confirm it as an absolute rule. Independent installations may still be reordered, and further testing is required to validate this dependency in other contexts.
</trajectory_skill>

<trajectory_skill id="CU01-R06">


### Skill: Glyph Installation and Dependency Management  
**Supported Rules**:  
1. **Install Glyph First**: The `install_glyph` tool successfully produces `glyph_ready` when executed, confirming it is a valid step for the required output.  
2. **Dependency Checks for Additional Components**: Installing components like `preview_ready` may require unobserved prerequisites (e.g., `layout_ready` or `print_ready`), as the `install_preview` step failed with a `missing_processing_prerequisite` error. This rules out the possibility of installing `preview_ready` without additional components.  
3. **Task Success Depends on Required Output**: The task’s success hinges on achieving `glyph_ready`, but other installations (e.g., `raster_ready`, `font_ready`) may proceed independently. However, the failure of `install_preview` highlights that untested dependencies could invalidate the entire workflow.  

**Unresolved Cases**:  
- The exact prerequisite missing for `install_preview` is unspecified (e.g., `layout_ready` or `pdf_ready`), leaving alternative explanations untested.  
- The task’s failure does not directly impact `glyph_ready`’s readiness, but the workflow’s termination suggests dependencies for unrelated components may still affect the outcome.  

**Applicability**: Use `install_glyph` as the first step to fulfill the required output. Subsequent installations must verify dependencies for components like `preview_ready` to avoid irreversible failures.
</trajectory_skill>

<trajectory_skill id="CU01-R07">


### Provisional Skill: Layout Installation Dependency Sequence  
**Supported Rule**: Installing the `layout_ready` component requires prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` components, as observed in the trajectory.  
**Applicability**: This sequence was successful in achieving the target output (`layout_ready`) and submission acceptance. However, the rule is **not generalizable**—it applies only to the specific conditions of this instance.  
**Unresolved Cases**:  
- **Untested Possibility**: Layout might be installable independently of some components (e.g., `runtime_ready` could be optional in other contexts).  
- **Evidence-Ruled Out**: Installing `layout_ready` without prior steps (e.g., skipping `text_ready`) would violate the single-use constraint, as seen in the trajectory’s failure to void the image when dependencies are unmet.  
**Alternative Explanations**: The observed sequence could be coincidental, or the dependencies might be implicit in the system’s rules (e.g., `layout_ready` requiring `text_ready` for functional completeness). Further testing is required to confirm or refute these hypotheses.  

**Key Observations**:  
- The trajectory’s success relied on installing components in the order: `runtime`, `glyph`, `font`, `text`, `layout`, then submission.  
- No work units were exhausted during valid steps, and no irreversible failures occurred.  
- The `submit_installation` step was valid only after all required outputs (including `layout_ready`) were available.
</trajectory_skill>

<trajectory_skill id="CU01-R08">


### Provisional Skill: Layout Installation Dependency  
**Supported Rules:**  
- **Install Layout** requires prior installation of **Glyph**, **Font**, and **Text** components (observed in steps 1–4).  
- **Independent installations** (e.g., Raster, Preview) may be attempted but are **not prerequisites** for the target output (`layout_ready`).  
- **Submission failure** due to missing prerequisites (e.g., Preview) does **not invalidate** prior successful installations (e.g., Layout).  

**Applicability:**  
- Valid for workflows where `layout_ready` is the sole required output.  
- Applies when `runtime_ready` is pre-installed (as in `starting_stock`).  

**Unresolved Cases:**  
- **Untested possibility:** Whether `preview_ready` or other components are implicitly required for submission.  
- **Evidence rules out:** Layout installation failure; the task failure stemmed from a separate prerequisite (Preview), not Layout itself.  

**Preserved Alternatives:**  
- The failure could involve other components (e.g., `export_ready`, `pdf_ready`) not tested here.  
- The order of installing non-target components (e.g., Raster) may affect submission but is not tied to Layout readiness.  

**Observations:**  
- `layout_ready` was achieved in step 4 with no prerequisites violated.  
- The final failure (step 6) involved `preview_ready` installation, unrelated to the target output.
</trajectory_skill>

<trajectory_skill id="CU01-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules:**  
1. **Prerequisite Independence:** Components can be installed in any order, as independent installations are legally reorderable (per `common_instructions`).  
2. **Component Dependencies:** The trajectory implies that installing `pdf_ready` requires prior installation of `layout_ready`, `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`. However, this is not explicitly enforced by the rules—these dependencies are inferred from the observed success of the sequence.  
3. **Resource Management:** Each installation consumes one work unit, and the remaining calls decrease accordingly. The sequence uses 6 work units (initial 11 → final 5).  

**Observations Establish:**  
- The sequence of installations (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`) successfully produces `pdf_ready` without voiding the image.  
- The final submission is accepted, confirming all required outputs (`pdf_ready`) are met.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., installing `pdf` before `layout` or `text`) may also work, but this case does not test such scenarios.  
- Whether some components (e.g., `export_ready`, `preview_ready`) are implicitly required for `pdf_ready` remains unverified.  

**Evidence Rules Out:**  
- Installing a component that is already ready (e.g., re-installing `runtime`) would void the image, but this case avoids such errors.  
- The trajectory does not test scenarios where prerequisites are missing (e.g., installing `pdf` without `layout`).  

**Unresolved Cases:**  
- The exact dependency chain for `pdf_ready` is not explicitly defined by the rules, relying instead on the observed success of the sequence.  
- The role of `starting_stock` (initially empty) in enabling the installation order is preserved but not explicitly tied to `pdf_ready`.  

This skill applies to workflows requiring `pdf_ready` but does not generalize to all component combinations or orders.
</trajectory_skill>

<trajectory_skill id="CU01-R10">


### Provisional Skill: PDF Installation Prerequisites  
**Supported Rules**:  
- **PDF Installation Dependency**: The `install_pdf` tool requires specific prerequisites to be installed before execution. These prerequisites are not explicitly listed in the tools but are inferred from the failure outcome.  
- **Prerequisite Absence**: The failure of `install_pdf` (due to a "missing_processing_prerequisite") indicates that critical components (e.g., `layout_ready`, `text_ready`, or others) were not installed, even though `runtime_ready` (from starting_stock) was present.  

**Observations**:  
- The trajectory shows `install_pdf` failed after installing `glyph_ready` and `raster_ready`, but no other components (e.g., `layout`, `text`, or `font`) were installed.  
- The `runtime_ready` component was available, but it was insufficient to satisfy the prerequisite for `pdf_ready`.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisites for `install_pdf` remain undetermined (e.g., could it require `layout_ready` or `text_ready`?).  
- **Evidence Rules Out**: The presence of `runtime_ready` alone is insufficient for `pdf_ready` installation.  

**Alternative Explanations**:  
- The failure might stem from a missing dependency not listed in the tools (e.g., a hidden component or an external prerequisite).  
- The order of installation (e.g., installing `raster` before `layout`) could affect the outcome, but this is not explicitly validated.  

**Applicability**: This skill applies to workflows requiring `pdf_ready` where dependencies must be verified before invoking `install_pdf`. Always inspect available_outputs prior to installation.
</trajectory_skill>

<trajectory_skill id="CU01-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install components in the sequence `runtime → glyph → font → text → screen → preview` to ensure prerequisite outputs are available before installing `preview_ready`.  
2. **Single-Use Installation**: Installing a component that is already ready voids the image, so verify availability via `inspect` before each `install_*` action.  
3. **Submission Condition**: Submit only when `preview_ready` is in `available_outputs` and all required outputs are fulfilled.  

**Observations**:  
- The trajectory successfully installs `preview_ready` after sequentially installing dependent components, with each step increasing `available_outputs` and reducing `work_units`.  
- The final submission was accepted, confirming the sequence meets the task’s requirements.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The evidence does not confirm whether `preview_ready` requires specific prior components (e.g., `screen_ready` or `text_ready`). Other sequences might work if dependencies exist.  
- **Reordering Validity**: While the observed order succeeded, independent installations may be reordered legally (per instructions), but this example does not test such alternatives.  

**Excluded Possibilities**:  
- Installing `preview_ready` before `runtime_ready` or other components would violate the single-use rule, as the trajectory shows no such attempt.  
- A "never" rule for component order is invalid; this example only demonstrates one valid path.  

**Applicability**: This skill applies to work orders requiring `preview_ready` where component dependencies are implicit but unspecified. Use with caution in cases where explicit dependencies may exist.
</trajectory_skill>

<trajectory_skill id="CU01-R12">


### Skill: Preview Installation Prerequisites  
**Supported Rules**:  
- **Preview Installation Dependency**: The `install_preview` tool requires specific prerequisites to be installed before execution. These prerequisites are not explicitly listed in the tool's description but are inferred from the failure in the trajectory.  
- **Prerequisite Failure**: The trajectory demonstrates that attempting to install `preview_ready` without fulfilling its dependencies results in a `candidate_void` error, confirming that missing prerequisites invalidate the installation.  

**Observations**:  
- The trajectory installs `glyph`, `font`, and `text` components successfully, but `install_preview` fails due to a `missing_processing_prerequisite`.  
- The available outputs before failure include `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but these are insufficient for `preview_ready`.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisites for `preview_ready` (e.g., `layout_ready`, `raster_ready`, or other components) remain undetermined. The failure does not specify which component is missing, leaving alternative explanations open.  
- **Ruled Out**: The failure explicitly rules out the possibility of installing `preview_ready` without fulfilling its prerequisites.  

**Applicability**:  
This skill applies to work orders requiring `preview_ready` as a target output. It emphasizes verifying prerequisite components (e.g., `layout`, `raster`, or others) before attempting `install_preview`. Independent installations (e.g., `install_font`, `install_text`) may proceed in parallel but must not conflict with dependencies.  

**Note**: A single example cannot confirm or deny all possible prerequisites. Further testing is required to identify the exact dependencies for `preview_ready`.
</trajectory_skill>

<trajectory_skill id="CU01-R13">


### Provisional Skill: Print Component Installation and Submission

**Supported Rules:**  
1. **Direct Installation of Required Output:** Installing the `install_print` tool directly produces the required output `print_ready`, fulfilling the work order's target.  
2. **Submission Condition:** Submission is valid only when all requested outputs (e.g., `print_ready`) are present in `available_outputs`.  
3. **Independent Reordering:** Components can be installed in any order, as long as prerequisites are met (e.g., no missing dependencies for `print_ready`).  

**Applicability:**  
- This skill applies to work orders requiring a single component (`print_ready`) with no interdependencies.  
- It assumes the supplier-locked component is available and no prerequisites (e.g., `runtime_ready`) are explicitly required for `print_ready` in this context.  

**Unresolved Cases:**  
- **Alternative Paths:** While the example installs `runtime`, `glyph`, and `raster` before `print`, the evidence does not confirm if these are prerequisites. They may be redundant or part of a suboptimal path.  
- **Generalization Risk:** A single successful trajectory cannot confirm whether `print_ready` always requires direct installation or if other components (e.g., `layout_ready`, `text_ready`) might be implicitly needed in other scenarios.  

**Observations:**  
- The trajectory confirms `install_print` produces `print_ready` without irreversible failure.  
- Submission succeeds only after `print_ready` is in `available_outputs`, validating the rule that submission depends on complete outputs.  
- No evidence rules out the possibility that other components (e.g., `layout_ready`) could be required for `print_ready` in different contexts.  

**Caveats:**  
- This skill assumes no hidden dependencies for `print_ready`. If dependencies exist, the observed steps may not be sufficient.  
- The order of installation (e.g., `runtime` before `print`) may be arbitrary, as the rules allow independent reordering.
</trajectory_skill>

<trajectory_skill id="CU01-R14">


### Skill: Targeted Component Installation for Print Readiness  
**Supported Rules:**  
- Install only components required for the target output (`print_ready`).  
- Avoid installing unrelated components (e.g., `install_export`) unless explicitly needed.  
- Verify prerequisites for each installation step using `inspect` before proceeding.  

**Applicability:**  
This rule applies when the required output is `print_ready` and the starting stock includes `runtime_ready`. Installing `print_ready` directly is the legal path, while installing non-essential components (e.g., `export`, `font`, `text`) risks voiding the image due to missing prerequisites or unnecessary steps.  

**Unresolved Cases:**  
- The failure of `install_export` in the trajectory may stem from an untested dependency (e.g., `layout_ready` or `pdf_ready`), but the evidence does not confirm this.  
- The absence of `print_ready` in the final outputs indicates that the correct action was not taken, but this does not rule out alternative paths (e.g., installing `print` before `export`).  

**Preserved Alternatives:**  
- The trajectory’s failure does not definitively prove `install_export` is unnecessary; it may have been a valid step in a different workflow.  
- The prerequisite for `install_export` could involve components not observed in the available outputs (e.g., `layout_ready`), but this remains untested.  

**Observations:**  
- The trajectory installed `glyph`, `raster`, `font`, and `text` without issue, but `install_export` failed due to a missing prerequisite.  
- The required output `print_ready` was never installed, leading to task failure.  
- `inspect` could have confirmed the absence of `print_ready` earlier, avoiding unnecessary steps.
</trajectory_skill>

<trajectory_skill id="CU01-R15">


### Skill: Sequential Installation for Raster Readiness  
**Supported Rules**:  
1. **Prerequisite Order**: Installing `runtime_ready` and `glyph_ready` before `raster_ready` is necessary for successful submission in this instance.  
   - Observed in steps 1–3: `install_runtime` → `install_glyph` → `install_raster` enabled `raster_ready` to be available for submission.  
   - **Untested Possibility**: Other sequences (e.g., `glyph` before `runtime`) might work if dependencies differ, but this case rules out skipping `runtime` or `glyph`.  

2. **Single-Use Installation**: Installing a component that is already ready (e.g., re-installing `runtime`) voids the image.  
   - **Evidence**: The trajectory avoided redundant installs, maintaining the image’s integrity.  

3. **Submission Condition**: All required outputs (`raster_ready`) must be available before `submit_installation`.  
   - **Observed**: Step 4 submitted successfully after `raster_ready` was added in step 3.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The example does not confirm if `raster_ready` requires components beyond `runtime` and `glyph` (e.g., `layout_ready` or `text_ready`).  
- **Work Unit Impact**: The trajectory used 3 work units (from 11 to 8), but the optimal number for other scenarios remains untested.  

**Applicability**: Valid for work orders requiring `raster_ready` with no pre-existing components. Not universally applicable to all dependency graphs.
</trajectory_skill>

<trajectory_skill id="CU01-R16">


### Skill: Dependency Validation for Component Installation  
**Supported Rules:**  
1. **Prerequisite Check:** Installing a component requires all its dependencies to be already installed and available.  
2. **Single-Use Constraint:** Installing a component that is already present or lacks prerequisites voids the image and ends the order.  
3. **Independent Installations:** Components not directly tied to the required output (e.g., `pdf_ready`) can be installed in any order, but their failure may indicate unmet dependencies.  

**Applicability:**  
- The trajectory confirms that `install_pdf` failed due to a missing prerequisite, ruling out the possibility of installing `pdf_ready` without its dependencies.  
- The success of `raster_ready` (the required output) is established, as it was installed after `text_ready`, `glyph_ready`, and `font_ready`, which are logically prior in the dependency chain.  

**Unresolved Cases:**  
- The exact prerequisite for `pdf_ready` is unspecified, leaving open possibilities (e.g., `layout_ready` or `preview_ready` might be required).  
- The failure of `install_pdf` does not invalidate earlier steps, as the main task (delivering `raster_ready`) was completed.  

**Alternative Explanations:**  
- The failure could stem from an untested dependency (e.g., `layout_ready` not being installed).  
- The order of installing `screen_ready` before `pdf_ready` might not affect the outcome, but this remains unverified.  

**Observations:**  
- `pdf_ready` installation failed with a prerequisite error, but `raster_ready` was successfully installed.  
- The sequence of installing `glyph`, `font`, `text`, and `raster` aligns with a logical dependency chain for the required output.
</trajectory_skill>

<trajectory_skill id="CU01-R17">


### Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules**:  
1. **Prerequisite Order**: Install components in the sequence `Runtime → Glyph → Font → Text → Screen` to ensure compatibility and avoid voiding the image. Each step depends on prior installations being successful.  
2. **Resource Management**: Use remaining work units efficiently (starting at 11, ending at 6) by avoiding redundant installations or premature submission.  
3. **Submission Condition**: Submit only when `screen_ready` is available, confirmed by the final inspection step.  

**Observations**:  
- The trajectory demonstrates that installing `runtime_ready` first is critical, as subsequent steps (e.g., `text_ready`) rely on it.  
- All components except `export_ready`, `layout_ready`, and `preview_ready` were installed, aligning with the goal of delivering `screen_ready`.  
- The process score increased incrementally, suggesting each installation was necessary and validated.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out installing non-sequential components (e.g., `font_ready` before `glyph_ready`) if they are independent. However, this trajectory’s success does not confirm or deny such possibilities.  
- **Prerequisite Dependencies**: While `runtime_ready` was installed first, the rules do not explicitly state it is a prerequisite for other components, leaving room for alternative interpretations.  

**Note**: This skill applies to cases where the target output (`screen_ready`) requires a specific sequence of installations. Always verify dependencies via `inspect` before proceeding.
</trajectory_skill>

<trajectory_skill id="CU01-R18">


### Provisional Skill: Screen Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing `screen_ready` requires prerequisite components not explicitly listed in the available outputs at the time of installation.  
- **Voidance Rule:** Attempting to install `screen_ready` without fulfilling its prerequisites permanently voids the image and ends the order.  

**Applicability:**  
This rule applies when the `screen_ready` installation fails due to missing prerequisites, as observed in the trajectory. The failure in the example confirms that prerequisites must be met before installation, but the specific components required remain unresolved.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisites for `screen_ready` (e.g., `layout_ready`, `text_ready`, or others) are not determined by this single instance.  
- **Ruled Out:** The possibility that `screen_ready` can be installed independently of other components, as the failure explicitly ties the voidance to missing prerequisites.  

**Observations:**  
- After installing `glyph_ready` and `raster_ready`, the attempt to install `screen_ready` failed, indicating dependencies beyond the available outputs (`glyph_ready`, `raster_ready`, `runtime_ready`).  
- The error "missing_processing_prerequisite" confirms the necessity of unmet dependencies, but their identity remains undetermined.  

**Alternative Explanations:**  
- The prerequisites might include components like `layout_ready` or `text_ready`, which were not installed in the trajectory.  
- The failure could also stem from an unlisted dependency or an interaction between components not explicitly mentioned.  

This skill emphasizes the need to verify all prerequisites before installing `screen_ready`, while acknowledging that further evidence is required to identify the specific dependencies.
</trajectory_skill>

<trajectory_skill id="CU01-R19">


### Provisional Skill: Text Installation Completes with `text_ready`  
**Supported Rules:**  
- **Install `text_ready` directly** to fulfill the required output (`text_ready`).  
- **Submission is valid** once `text_ready` is available, regardless of other installed components.  
- **Independent installations** (e.g., `runtime_ready`, `font_ready`) are optional and do not affect the validity of the task.  

**Observations:**  
- The trajectory successfully completes the task by installing `text_ready` as the final step, with submission accepted.  
- Other components (e.g., `runtime`, `font`, `glyph`) were installed but are not prerequisites for `text_ready`.  

**Unresolved Cases:**  
- **Untested possibility:** Could `text_ready` depend on other components (e.g., `font_ready`) in different contexts?  
- **Evidence rules out:** The current trajectory confirms `text_ready` can be achieved independently.  

**Alternative Explanations:**  
- The inclusion of non-essential components (e.g., `runtime`, `glyph`) might reflect a broader workflow or system dependencies not tied to the specific task.  
- The order of installations (e.g., `runtime` first) does not impact the success of the task, as the required output is achieved independently.  

**Applicability:**  
This skill applies to tasks where the required output is a standalone component (e.g., `text_ready`). For tasks with interdependent components, additional rules would be needed.
</trajectory_skill>

<trajectory_skill id="CU01-R20">


### Skill: Text Installation Dependency  
**Supported Rules**:  
- **Prerequisite Order**: Installing `text_ready` requires prior installation of `font_ready` and `glyph_ready`.  
- **Independent Installations**: Components like `runtime_ready` (supplied pre-installation) do not interfere with Text installation.  
- **Failure Condition**: Attempting to install unrelated components (e.g., `pdf_ready`) after Text installation may fail due to unmet prerequisites, but this does not invalidate the Text installation process.  

**Observations**:  
- The trajectory confirms that `text_ready` was successfully achieved after installing `font_ready` and `glyph_ready`, with no conflicts from pre-existing `runtime_ready`.  
- The failed `pdf_ready` installation (due to a missing prerequisite) is unrelated to the Text workflow and does not affect the validity of the Text installation steps.  

**Unresolved Cases**:  
- The exact prerequisites for `pdf_ready` are untested in this context.  
- Alternative dependencies for `text_ready` (e.g., `layout_ready` or `raster_ready`) were not explored, leaving open the possibility of additional requirements in other scenarios.  

**Applicability**:  
This skill applies to work orders requiring `text_ready` as the final output, provided `font_ready` and `glyph_ready` are installed first. Independent components (e.g., `runtime_ready`) can coexist without conflict.
</trajectory_skill>