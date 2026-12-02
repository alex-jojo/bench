<trajectory_skill id="CU12-R01">


### Provisional Skill: Export Installation Dependency Chain

**Supported Rules:**  
1. **Direct Installation Sufficiency**: The `install_export` tool directly produces `export_ready`, which is the required output. This confirms that installing the Export component alone is sufficient to meet the task's goal.  
2. **Prerequisite Order**: The trajectory installs components in a sequence (`runtime`, `glyph`, `font`, `layout`, `pdf`, then `export`). While the required output is `export_ready`, the observed steps suggest dependencies where earlier components may be prerequisites for `export_ready`. However, this is **not definitively proven**—the absence of errors does not confirm necessity.  
3. **Independent Installations**: Components like `runtime`, `font`, or `layout` are installed independently of the target output. Their inclusion is **untested** but allowed, as the system does not enforce strict dependency rules.  

**Observations:**  
- The `export_ready` output is achieved only after installing the Export component, confirming its direct role.  
- Earlier installations (e.g., `runtime`, `font`) do not fail or block the process, indicating they are **not strictly required** for `export_ready`.  
- The system permits installing non-target components without invalidating the workflow, preserving flexibility.  

**Unresolved Cases:**  
- **Dependency Uncertainty**: The sequence of installations may reflect implicit dependencies (e.g., `export` requires `layout`), but this is **not confirmed** by the evidence.  
- **Redundant Steps**: Installing components like `pdf` or `glyph` could be unnecessary, yet the trajectory includes them. This suggests **alternative explanations** (e.g., workflow defaults, user error, or unobserved rules).  

**Conclusion:**  
The trajectory demonstrates that `install_export` is sufficient for the task, but the inclusion of other components remains untested. The evidence neither rules out nor confirms their necessity, leaving room for alternative interpretations.
</trajectory_skill>

<trajectory_skill id="CU12-R02">


### Provisional Skill: Export Installation Dependency Management  
**Supported Rules:**  
- **Prerequisite Check:** Before installing `export_ready`, ensure all required components (e.g., `layout_ready`, `text_ready`, or others) are installed. The failure in this case was due to a missing prerequisite, as the `install_export` step was voided.  
- **Order of Operations:** Independent installations (e.g., `install_font`, `install_glyph`) can be reordered, but critical dependencies must be resolved before attempting `install_export`.  

**Observations Established:**  
- The trajectory shows `install_export` failed with a `missing_processing_prerequisite` error, confirming that prerequisites are mandatory for successful export installation.  
- The available outputs at failure were `font_ready`, `glyph_ready`, and `runtime_ready`, but no evidence exists to confirm whether these suffice or if additional components (e.g., `layout_ready`, `text_ready`) are required.  

**Untested Possibilities vs. Rules Out:**  
- **Rules Out:** The example invalidates the possibility of installing `export_ready` without resolving its prerequisites.  
- **Untested:** The exact prerequisites for `export_ready` remain unresolved (e.g., whether `layout_ready` or `text_ready` is required). Alternative explanations (e.g., missing `pdf_ready` or `raster_ready`) are preserved.  

**Note:** A single failure does not confirm or deny all potential dependencies. The skill emphasizes dependency verification but does not specify exact prerequisites.
</trajectory_skill>

<trajectory_skill id="CU12-R03">


### Provisional Skill: Font Installation for Workstation Readiness

**Supported Rules:**  
1. **Direct Installation:** The `install_font` tool directly produces the required output `font_ready`, fulfilling the task's goal.  
2. **Submission Dependency:** Submission (`submit_installation`) is valid only when `font_ready` is available in `available_outputs`.  
3. **Independent Reordering:** Non-critical components (e.g., `runtime_ready`, `glyph_ready`) may be installed in any order, as their presence does not affect the validity of `font_ready` or the task outcome.  

**Observations:**  
- The trajectory confirms that installing `font_ready` (via `install_font`) was sufficient to trigger submission and task success.  
- Preceding installations of `runtime_ready` and `glyph_ready` were unnecessary for the task but did not invalidate the workflow.  

**Unresolved Cases:**  
- **Untested Possibility:** Could the task succeed without installing `runtime_ready` or `glyph_ready`? The evidence does not rule this out, as the task was completed with only `font_ready`.  
- **Alternative Explanation:** The inclusion of `runtime_ready` and `glyph_ready` might reflect a broader system setup, but their absence does not preclude task completion.  

**Applicability:**  
This skill applies to work orders requiring `font_ready` as the sole output. For tasks with additional dependencies, further analysis of component relationships is needed.
</trajectory_skill>

<trajectory_skill id="CU12-R04">


### Provisional Skill: Font Installation Dependency  
**Supported Rule:** Installing the `font_ready` component requires prior installation of `glyph_ready` and `runtime_ready` components.  
**Applicability:** This dependency is established in the trajectory, where `install_font` succeeded after `install_glyph` and `runtime_ready` (from starting stock) were already available.  

**Observed Validations:**  
- The sequence `install_glyph` → `install_font` → `install_text` completed without voiding the image, confirming that `font_ready` can be achieved with `glyph_ready` and `runtime_ready` in place.  
- The failure of `install_pdf` (due to `candidate_void`) introduces an untested possibility: **PDF installation may depend on additional prerequisites not fulfilled in this case** (e.g., `layout_ready` or `preview_ready`), but this is not ruled out by the evidence.  

**Unresolved Cases:**  
- The `install_text` step was performed independently of the target output (`font_ready`), suggesting unrelated operations may be reordered.  
- The failure of `install_pdf` does not invalidate prior steps, but it highlights that **not all components (e.g., PDF) are guaranteed to succeed without further dependencies**.  

**Preserved Alternatives:**  
- The `font_ready` installation could still fail if `glyph_ready` or `runtime_ready` were missing, but this was not tested in this instance.  
- The `candidate_void` error for `install_pdf` might stem from resource exhaustion (e.g., work units) or unobserved prerequisites, not directly tied to the Font installation.  

**Conclusion:** The trajectory confirms that `font_ready` can be achieved with `glyph_ready` and `runtime_ready`, but does not establish universal rules for other components.
</trajectory_skill>

<trajectory_skill id="CU12-R05">


### Provisional Skill: Runtime Prerequisite for Glyph Installation  
**Supported Rule**: Installing the `Runtime` component (`runtime_ready`) is a prerequisite for successfully installing the `Glyph` component (`glyph_ready`) in this instance.  
**Applicability**: This dependency was observed in the trajectory where `install_runtime` (step 1) was executed before `install_glyph` (step 3), leading to a successful submission. The `Runtime` installation enabled the subsequent `Glyph` installation, as evidenced by the availability of `runtime_ready` prior to `glyph_ready`.  

**Unresolved Cases**:  
- **Alternative Explanation**: The observed sequence might reflect a coincidental order rather than a strict dependency. Other trajectories could potentially install `Glyph` without `Runtime` if the system allows parallel or conditional dependencies.  
- **Untested Possibility**: It is possible that `Runtime` is not universally required for `Glyph` installation, as the common instructions permit reordering of independent installations. This instance does not confirm or deny broader rules.  

**Conclusion**: The evidence supports a provisional rule that `Runtime` precedes `Glyph` in this case, but no generalization is warranted without further validation. Submission success relied on both components being installed, aligning with the required output `glyph_ready`.
</trajectory_skill>

<trajectory_skill id="CU12-R06">


### Skill: Targeted Component Installation with Dependency Awareness

**Supported Rules:**  
1. **Install Only Required Components:** Focus on the `required_output` (e.g., `glyph_ready`) and avoid installing unrelated components (e.g., `print_ready`) unless explicitly needed.  
2. **Dependency Checks:** Verify prerequisites for each installation. Installing a component without its dependencies voids the image and ends the order.  
3. **Reuse Supplied Outputs:** Leverage `starting_stock` (e.g., `runtime_ready`) to minimize redundant installations.  

**Applicability:**  
- Valid for work orders with a single `required_output` and no explicit dependency chains.  
- Assumes dependencies are explicitly listed in the `required_output` or inferred from the task title (e.g., "Glyph installation").  

**Unresolved Cases:**  
- **Untested Possibility:** Some components (e.g., `print_ready`) may depend on indirectly related outputs (e.g., `text_ready` or `layout_ready`). The evidence does not confirm or deny these dependencies.  
- **Rule Limitation:** The example does not establish a general "never install extra components" rule. Extra installations may be safe if dependencies are met.  

**Observations:**  
- The trajectory successfully installed `glyph_ready` but failed when attempting `print_ready` due to a voided candidate, confirming that missing prerequisites invalidate the image.  
- Installing `font_ready`, `layout_ready`, and `text_ready` was unnecessary for the task but did not trigger a failure, suggesting these components may have independent dependencies or the system tolerates their installation.  

**Conclusion:**  
Prioritize the `required_output` and explicitly check dependencies for each installation. Avoid assumptions about indirect dependencies, as they may lead to irreversible failures.
</trajectory_skill>

<trajectory_skill id="CU12-R07">


### Provisional Skill: Layout Installation Sequence  
**Supported Rules**:  
- **Dependency Order**: Installing `layout_ready` requires prior installation of `runtime_ready`, `glyph_ready`, and `font_ready` in any sequence, as demonstrated in the trajectory.  
- **Submission Condition**: `submit_installation` is valid only when `layout_ready` is present in `available_outputs`.  
- **Resource Management**: Each installation consumes one work unit, and the order must avoid redundant installations (e.g., installing a component already in `available_outputs` voids the image).  

**Applicability**:  
- This sequence applies to work orders requiring `layout_ready` as the sole `required_output`, with no prior components in `starting_stock`.  
- The trajectory confirms that installing `layout_ready` after `runtime`, `glyph`, and `font` components succeeds, but does not establish this as a universal dependency rule.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The evidence does not rule out scenarios where `layout_ready` might depend on other components (e.g., `pdf_ready`, `preview_ready`) not tested here.  
- **Order Flexibility**: While the trajectory uses a specific sequence, the rules allow reordering independent installations (e.g., `install_font` could precede `install_glyph`).  

**Observations**:  
- The trajectory’s success validates that installing `layout_ready` after prerequisite components (as inferred from the sequence) is a valid path.  
- No irreversible failures occurred, and submission was accepted upon completing `layout_ready`.  

**Caveats**:  
- A single instance cannot confirm or deny dependency rules (e.g., `layout_ready` might require `raster_ready` in other cases).  
- Work unit and call counts must be tracked to avoid premature submission or image voidance.
</trajectory_skill>

<trajectory_skill id="CU12-R08">


### Provisional Skill: **Dependency Verification for Preview Installation**

**Supported Rules:**  
- **Preview Installation Prerequisites:** Installing `preview_ready` requires all components listed in `required_output` (e.g., `layout_ready`, `raster_ready`, etc.) and any implicit dependencies (e.g., `font_ready`, `text_ready`) to be fully installed and validated.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image, ending the order.  
- **Order of Operations:** Independent installations may be reordered, but dependencies must be resolved before attempting critical steps (e.g., `preview_ready`).  

**Applicability:**  
This rule applies when `preview_ready` is installed after `layout_ready`, `raster_ready`, or other components. It is critical in workflows where `preview_ready` is a final step, as its failure voids the entire image.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact missing prerequisite for `preview_ready` in this case (e.g., `export_ready`, `screen_ready`, or a missing intermediate step) remains unspecified.  
- **Alternative Explanation:** The failure could stem from an unlisted dependency (e.g., a resource constraint or a prerequisite not explicitly tied to `preview_ready`).  

**Observations:**  
- The trajectory shows `preview_ready` failed during installation, triggering a void and task failure.  
- Prior steps installed `layout_ready`, `raster_ready`, and other components, but the system ruled out their sufficiency for `preview_ready`.  
- No explicit dependency chain was validated before attempting `preview_ready`.  

**Conclusion:**  
The evidence rules out installing `preview_ready` without confirming all prerequisites, but the exact requirements remain undetermined. Independent installations must prioritize dependency checks to avoid voiding the image.
</trajectory_skill>

<trajectory_skill id="CU12-R09">


### Provisional Skill: PDF Installation Sequence  
**Supported Rules**:  
- **Dependency Order**: The successful trajectory establishes that installing `runtime`, `glyph`, `font`, `layout`, and `pdf` in sequence (without prerequisites missing) achieves the required `pdf_ready` output. This order aligns with the observed steps where each component was installed incrementally, and no irreversible failures occurred.  
- **Independent Installations**: Components like `runtime`, `glyph`, and `font` were installed independently of each other, suggesting they do not have direct dependencies on one another in this context.  
- **Final Submission**: Once all required components (including `pdf`) are installed, `submit_installation` completes the task successfully.  

**Unresolved Cases**:  
- **Alternative Sequences**: While the observed order worked, other sequences (e.g., installing `layout` before `font`) might also be valid if dependencies exist but were not tested here. The evidence does not rule out such possibilities.  
- **Prerequisite Ambiguity**: The absence of explicit dependency rules (e.g., `layout` requiring `font`) means alternative explanations for the observed order remain plausible.  

**Observations**:  
- The trajectory avoided irreversible failures, confirming that the installed components did not conflict with prerequisites.  
- The final `pdf_ready` output was achieved only after installing all preceding components, reinforcing the sequence’s validity in this case.  

**Note**: This skill applies to scenarios where the required output (e.g., `pdf_ready`) depends on a chain of components with no conflicting prerequisites. However, it does not establish universal rules for all installation workflows.
</trajectory_skill>

<trajectory_skill id="CU12-R10">


### Provisional Skill: PDF Installation Prerequisites  
**Supported Rules**:  
- **Install PDF requires prerequisite components** (e.g., `layout_ready`, `text_ready`, or others not explicitly listed).  
- **Missing prerequisites void the installation attempt** (as seen in the failed `install_pdf` step).  
- **Independent installations may be reordered**, but dependencies must be resolved before installing PDF.  

**Observations**:  
- The trajectory shows `install_pdf` failed with a `missing_processing_prerequisite` error after installing `font_ready`, `glyph_ready`, and `runtime_ready`.  
- The starting stock included `runtime_ready`, but this alone was insufficient for PDF installation.  
- The failure rules out the possibility that PDF could be installed without additional components.  

**Unresolved Cases**:  
- The exact prerequisite(s) for `install_pdf` are not specified in the evidence. Possible candidates include `layout_ready`, `text_ready`, or other components not installed in this case.  
- The failure does not confirm or deny dependencies on components like `preview_ready` or `raster_ready`.  

**Alternative Explanations**:  
- The PDF installation might require a combination of components (e.g., `layout` and `text`) not installed here.  
- The prerequisite could be a hidden dependency not listed in the tool descriptions (e.g., a system-level requirement).  

**Applicability**:  
This skill applies to workflows requiring PDF installation, emphasizing the need to verify and install all prerequisites before attempting the task.
</trajectory_skill>

<trajectory_skill id="CU12-R11">


### Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules**:  
- Install components in an order that progressively builds prerequisites for the target output (`preview_ready`).  
- Use `inspect` to verify available outputs before installing new components.  
- Submit only when all required outputs (e.g., `preview_ready`) are explicitly listed in `available_outputs`.  

**Applicability**:  
This sequence works for tasks requiring `preview_ready` as the final output. The trajectory shows that installing `runtime`, `glyph`, `font`, `text`, `raster`, and `screen` before `preview` avoids conflicts, but dependencies are not explicitly defined in the rules.  

**Unresolved Cases**:  
- **Prerequisite Dependencies**: The example assumes `preview` requires prior installations (e.g., `runtime`, `text`), but the rules do not explicitly state these dependencies. Other orders might also succeed.  
- **Alternative Paths**: Could `preview` be installed earlier without those components? The evidence does not rule this out, as the task succeeded with the given sequence.  

**Observations**:  
- `preview_ready` was achieved after installing six other components, suggesting implicit dependencies.  
- No irreversible failures occurred, confirming valid installation steps.  
- Submission succeeded only after `preview_ready` was explicitly in `available_outputs`.  

**Caveat**:  
A single successful trajectory cannot confirm universal dependencies. Other orders may also work, but this sequence is valid under the observed conditions.
</trajectory_skill>

<trajectory_skill id="CU12-R12">


### Provisional Skill: Preview Installation Dependency  
**Supported Rules**:  
1. **Prerequisite Chain**: Installing `preview_ready` requires prior installation of `layout_ready` and `raster_ready` (untested possibility).  
2. **Component Exhaustion**: The trajectory installs `glyph`, `font`, `text`, and `runtime` but fails at `preview`, indicating missing prerequisites (e.g., `layout` or `raster`).  
3. **Void Risk**: Installing `preview` without required dependencies voids the image (observed in step 4).  

**Applicability**:  
- Applies when `preview_ready` is the target output and `layout_ready`/`raster_ready` are not yet installed.  
- Validates that `preview` depends on components not explicitly listed in the starting stock or earlier steps.  

**Unresolved Cases**:  
- The exact missing prerequisite(s) for `preview` remain untested (could be `layout`, `raster`, or another component).  
- The order of installation (e.g., `layout` before `preview`) is not confirmed.  

**Observations**:  
- Steps 1–3 install `glyph`, `font`, `text`, and `runtime` without failure.  
- Step 4 fails due to `missing_processing_prerequisite`, ruling out sufficiency of the installed components.  
- The starting stock only includes `runtime_ready`, so other dependencies must be unlocked via additional installations.  

**Alternative Explanations**:  
- The failure might stem from a missing `layout_ready` (tested in step 4).  
- The failure might stem from a missing `raster_ready` (untested).  
- The failure could involve a different unlisted dependency (e.g., `screen_ready` or `pdf_ready`).  

**Action Guidance**:  
- Prioritize installing `layout` and `raster` before `preview` to avoid voiding the image.  
- Use `inspect` to verify available outputs before attempting `preview` installation.
</trajectory_skill>

<trajectory_skill id="CU12-R13">


### Provisional Skill: Print Component Installation for Required Output  
**Supported Rules:**  
- **Critical Step:** Installing the `install_print` tool directly produces `print_ready`, the required output for the task. This is confirmed by the trajectory, where `print_ready` becomes available after step 6 and submission succeeds.  
- **Independent Installations:** The order of installing other components (e.g., `runtime`, `glyph`, `font`, etc.) is not strictly required for `print_ready`, as the trajectory shows these components were installed before `print`, but their absence would not inherently prevent `print_ready` from being achieved.  
- **Single-Use Constraint:** Installing `print` after `print_ready` is already available would void the image, but the trajectory avoids this by ensuring `print_ready` is only installed once.  

**Observations:**  
- The trajectory demonstrates that `print_ready` is achieved via `install_print`, and submission succeeds when all required outputs (including `print_ready`) are present.  
- No evidence rules out the possibility that `print_ready` could be achieved without prior installations (e.g., `runtime` or `text`), but the steps show these components were installed first. This does not confirm dependency, only correlation.  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The trajectory does not explicitly test whether `print_ready` requires other components (e.g., `layout` or `text`). While the steps install them first, this could be coincidental or part of a broader dependency chain.  
- **Alternative Paths:** It is untested whether `print_ready` could be achieved via a different sequence (e.g., installing `print` before other components) without voiding the image.  

**Applicability:**  
This skill applies to tasks requiring `print_ready` as the sole required output. It does not generalize to workflows where additional dependencies (e.g., `layout` or `export`) are explicitly needed.  

**Caveats:**  
- A single successful trajectory cannot confirm universal rules (e.g., "Print always requires Runtime").  
- The absence of errors during installation does not confirm the absence of hidden dependencies.
</trajectory_skill>

<trajectory_skill id="CU12-R14">


### Skill: Print Installation Prerequisites  
**Supported Rules:**  
- **Install Print** requires the **Text** component to be installed (observed in step 4).  
- **Install Print** may depend on **Layout** (installed in step 3) or **Runtime** (supplied in starting stock).  
- **Missing Prerequisite** in step 5 caused failure; evidence rules out **Text**, **Layout**, and **Runtime** as missing.  

**Observations:**  
- **Text_ready** (step 4) and **Layout_ready** (step 3) were installed, yet **install_print** failed.  
- **Runtime_ready** (supplied) was present, but the error suggests an unmet dependency.  
- **Available outputs** before step 5 included: `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, `text_ready`.  

**Unresolved Cases:**  
- The exact missing prerequisite for **install_print** is **undetermined** (could be **Export**, **Preview**, or another untested component).  
- **Print_ready** requires **Text_ready** (confirmed), but **additional dependencies** (e.g., **Raster** or **Screen**) may be required.  

**Alternative Explanations:**  
- **Print** might depend on **Font** (installed in step 2) or **Glyph** (step 1).  
- A **work unit shortage** (remaining: 6) could have caused the failure, but the error explicitly states "missing_processing_prerequisite."  

**Conclusion:**  
The failure indicates **Print** requires **unidentified prerequisites** beyond **Text**, **Layout**, and **Runtime**. Reinstalling **Print** after verifying all dependencies (e.g., **Export**, **Preview**) may resolve the issue.
</trajectory_skill>

<trajectory_skill id="CU12-R15">


### Provisional Skill: Sequential Component Installation for Raster Readiness

**Supported Rules:**  
1. **Dependency Chain:** Install components in the order `runtime → glyph → font → text → raster` to ensure prerequisites are met before installing `raster_ready`. This sequence aligns with the observed success in the trajectory.  
2. **Prerequisite Validation:** Each installation step adds a new output to `available_outputs`, confirming that missing components are installed incrementally.  
3. **Submission Condition:** All required outputs (`raster_ready`) must be installed before calling `submit_installation`.  

**Applicability:**  
- This sequence is valid for the specific case where `raster_ready` depends on prior components (e.g., `text_ready`, `font_ready`).  
- Independent installations may still be reordered if dependencies are explicitly satisfied (e.g., `runtime` is a foundational component).  

**Unresolved Cases:**  
- **Alternative Orders:** The trajectory does not test installing `raster` before `text` or `font`, so it is an untested possibility.  
- **Component Dependencies:** The evidence does not clarify if `raster` requires specific other components (e.g., `layout` or `preview`), leaving alternative explanations open.  

**Evidence-Ruled Out:**  
- Installing `raster` without prior steps (e.g., skipping `text` or `font`) would likely fail, as the trajectory’s success relies on incremental installation.  

**Note:** This skill is context-specific to the observed trajectory and does not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="CU12-R16">


### Provisional Skill: Component Installation Order and Prerequisite Validation

**Supported Rules:**  
1. **Sequential Installation:** Components must be installed in an order that satisfies dependencies. For example, `install_glyph`, `install_font`, `install_text`, `install_layout`, and `install_raster` were successfully installed sequentially without conflicts.  
2. **Prerequisite Sensitivity:** Installing a component (e.g., `install_preview`) requires all its dependencies to be present. The failure of `install_preview` (due to `missing_processing_prerequisite`) indicates an unmet dependency, though the specific missing component is unresolved.  
3. **Single-Use Installation:** Installing a component that is already ready or has missing prerequisites voids the image. This was avoided in steps 1–5, where all installed components were initially missing.  

**Observations Established:**  
- The trajectory confirms that installing `raster_ready` is achievable by first installing `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`.  
- The failure of `install_preview` (step 6) rules out the possibility that `preview_ready` can be installed after `raster_ready` alone, but does not specify which prerequisite was missing.  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains untested. It could depend on an unstated component (e.g., `install_print`, `install_pdf`, or `install_screen`) or a dependency chain not yet explored.  
- The failure does not invalidate earlier steps, as the image was not voided until the final attempt.  

**Alternative Explanations:**  
- The missing prerequisite might be a component not listed in the tools (e.g., a non-`install_*` dependency).  
- The prerequisite could be a resource (e.g., `work_units`) rather than a component, though the `work_units` count decreased predictably during installation.  

**Conclusion:**  
The trajectory demonstrates that installing `raster_ready` is feasible via a specific sequence, but `preview_ready` requires an additional step not yet identified. The failure of `install_preview` does not invalidate prior steps, preserving the possibility of alternative dependencies.
</trajectory_skill>

<trajectory_skill id="CU12-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules:**  
1. **Dependency Chain:** To achieve `screen_ready`, install components in the order: `runtime`, `glyph`, `font`, `text`, `raster`, then `screen`. This sequence aligns with the observed trajectory where each step added a new component to `available_outputs` without voiding the image.  
2. **Prerequisite Reuse:** Reuse outputs from earlier installations (e.g., `runtime_ready` enables subsequent steps).  
3. **Submission Condition:** Submit only when `screen_ready` is explicitly present in `available_outputs` (confirmed in step 7).  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out other valid sequences (e.g., installing `layout` or `preview` before `raster`). Dependencies may vary based on hidden rules.  
- **Work Unit Impact:** The trajectory used 6 work units (initial 11 → final 5), but the optimal count for other workflows remains untested.  

**Observations:**  
- The trajectory avoided irreversible failures by installing components incrementally, ensuring no prerequisites were missing.  
- `screen_ready` was the final component installed, confirming it is the sole required output for task completion.  

**Caveats:**  
- This sequence is provisional; other valid paths may exist if dependencies differ.  
- The example does not establish a universal rule for all workflows.
</trajectory_skill>

<trajectory_skill id="CU12-R18">


### Skill: Screen Installation Prerequisite Dependency  
**Supported Rules**:  
- Installing `screen_ready` requires unobserved prerequisites not fulfilled in this trajectory (e.g., components like `layout_ready`, `text_ready`, or `preview_ready`).  
- The presence of `font_ready`, `glyph_ready`, and `runtime_ready` alone is insufficient to satisfy the installation of `screen_ready`.  
- The failure of `install_screen` confirms a missing dependency, but the specific prerequisite remains unresolved.  

**Observations**:  
- After installing `font_ready` and `glyph_ready`, the system had `runtime_ready` (from starting stock) and these three outputs.  
- The attempt to install `screen_ready` failed with `missing_processing_prerequisite`, ruling out the possibility that the existing components were sufficient.  

**Unresolved Cases**:  
- The exact prerequisite for `screen_ready` is untested and not identified in this instance.  
- The dependency may involve components not installed (e.g., `layout_ready`, `text_ready`, or others) or an implicit order of installation.  

**Applicability**:  
This rule applies to instances where `screen_ready` is required, but the trajectory includes incomplete component installation. It does not establish an "always" or "never" rule for all cases.
</trajectory_skill>

<trajectory_skill id="CU12-R19">


### Provisional Skill: Text Installation Sequence  
**Supported Rules**:  
- Installing `runtime`, `glyph`, `font`, and `text` components in sequence reliably produces `text_ready` when all prerequisites are met.  
- Each installation step must be performed before the next, as observed in the trajectory.  
- Submission is valid once `text_ready` is available, confirmed by the terminal `publication_accepted` outcome.  

**Applicability**:  
This sequence applies to work orders requiring `text_ready` as the sole output, with no conflicting components in `starting_stock`.  

**Unresolved Cases**:  
- **Alternative Order**: The evidence does not rule out other installation orders (e.g., `font` before `glyph`) if dependencies exist.  
- **Prerequisite Dependencies**: The trajectory assumes no explicit dependencies between `runtime`, `glyph`, `font`, and `text`, but untested interactions could affect validity.  
- **Resource Constraints**: The example used 4 installation steps and 1 submission, but resource limits (e.g., `work_units`) might alter the optimal path in other cases.  

**Observations**:  
- `runtime_ready` was installed first, followed by `glyph_ready`, `font_ready`, and finally `text_ready`, aligning with the observed `available_outputs` progression.  
- No irreversible failures occurred, and submission succeeded, confirming the sequence’s validity in this instance.  

**Caveats**:  
- A single successful trajectory cannot confirm this sequence is universally optimal.  
- Other paths may exist if dependencies (e.g., `font` requiring `glyph`) are enforced.  
- The `submit_installation` tool requires all requested outputs (`text_ready`) to be present, which was satisfied here.
</trajectory_skill>

<trajectory_skill id="CU12-R20">


### Skill: Text Installation Dependency  
**Supported Rule**: Installing `text_ready` requires prior installation of `glyph_ready` and `font_ready`.  
**Applicability**: Valid when `text_ready` is the target output and `glyph_ready`, `font_ready`, and `runtime_ready` (from starting stock) are available.  
**Observations**:  
- `text_ready` was successfully produced after installing `glyph_ready` (step 1) and `font_ready` (step 2).  
- Installing `screen_ready` (step 4) failed due to a missing prerequisite, voiding the image. This rules out unnecessary installations beyond the required chain.  

**Unresolved Cases**:  
- Could other components (e.g., `layout_ready`, `raster_ready`) indirectly affect `text_ready`?  
- Is `runtime_ready` (supplied) a hidden dependency for `text_ready`?  

**Preserved Alternatives**:  
- The failure in step 4 does not confirm or deny dependencies for `text_ready` itself.  
- `glyph_ready` and `font_ready` may be sufficient, but other combinations could also work.  

**Action Guidance**: Install `glyph_ready` and `font_ready` before `text_ready` to avoid voiding the image. Avoid installing unrelated components (e.g., `screen_ready`) unless explicitly required.
</trajectory_skill>