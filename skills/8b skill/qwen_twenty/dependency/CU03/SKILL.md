<trajectory_skill id="CU03-R01">


### Provisional Skill: Export Installation Sequence  
**Supported Rules:**  
- **Install Export Directly:** The required output `export_ready` is achieved by installing the `install_export` tool, which produces `export_ready`.  
- **Independent Installations May Be Reordered:** The trajectory shows intermediate installations of unrelated components (`runtime`, `glyph`, `font`, etc.) before `export_ready`, but these are not prerequisites for `export_ready`. The order of installing non-dependent components is flexible.  
- **No Prerequisite for Export:** The evidence does not establish dependencies between `export_ready` and other components (e.g., `layout_ready`, `pdf_ready`). Installing `export` succeeds without requiring prior installations of these.  

**Observations:**  
- The `export_ready` output is produced in step 7, after installing other components, but no failure occurs.  
- The `submit_installation` step succeeds with all required outputs (`export_ready`) and other components, indicating they are not mandatory for the task.  

**Unresolved Cases:**  
- **Alternative Explanation:** The installation of non-`export` components might be part of a larger workflow (e.g., dependencies for other tasks), but the evidence does not confirm this.  
- **Untested Possibility:** It is possible that `export_ready` requires specific pre-installed components (e.g., `layout_ready`), but the trajectory’s success without them rules out this scenario for this instance.  

**Applicability:**  
This skill applies to work orders requiring `export_ready` as the sole output. If additional outputs are needed, intermediate installations may be required, but they are not mandated for `export_ready` alone.
</trajectory_skill>

<trajectory_skill id="CU03-R02">


### Provisional Skill: Export Installation Prerequisites  
**Supported Rules:**  
- **Dependency Check:** Installing `export_ready` requires all prerequisite components to be fully installed and available.  
- **Order Sensitivity:** Components must be installed in a sequence that satisfies dependencies (e.g., `layout_ready`, `text_ready`, or others not explicitly listed in this case).  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image, necessitating restarts.  

**Observations:**  
- The trajectory failed when attempting `install_export` after installing `glyph_ready`, `font_ready`, and `runtime_ready`. The failure cited "missing_processing_prerequisite," indicating a dependency gap.  
- The starting stock included `runtime_ready`, but this alone was insufficient for `export_ready`.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact missing prerequisite (e.g., `layout_ready`, `text_ready`, or another component) remains unidentified.  
- **Rule Limitation:** This case does not establish an "always" or "never" rule for `export_ready` dependencies, as alternative configurations may succeed.  

**Action Guidance:**  
- Inspect available outputs before installing `export_ready` to confirm all required components are present.  
- Reorder installations to address unresolved dependencies if the task is restarted.  

**Caveat:** This skill applies to the observed failure scenario but does not rule out other valid configurations where additional components (e.g., `layout_ready`) might suffice.
</trajectory_skill>

<trajectory_skill id="CU03-R03">


### Provisional Skill: Font Installation and Submission Workflow

**Supported Rules:**  
1. **Direct Installation of Required Output:** The `install_font` tool must be used to produce `font_ready`, which is the sole required output for this task.  
2. **Independent Installation Order:** Components like `runtime_ready` or `glyph_ready` can be installed in any order, as their presence does not affect the validity of the `font_ready` output.  
3. **Submission Condition:** Once `font_ready` is installed, the `submit_installation` tool can be used to finalize the work order, provided no prerequisites are violated.  

**Observations:**  
- The trajectory demonstrates that installing `font_ready` directly (step 3) succeeded without requiring prior installations of `runtime_ready` or `glyph_ready`.  
- The inclusion of `runtime_ready` and `glyph_ready` in the available outputs after steps 1 and 2 does not indicate dependency but reflects the system's behavior of accumulating outputs from installed components.  
- The submission was accepted (task success) after `font_ready` was installed, confirming that the required output alone suffices for task completion.  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The trajectory does not clarify whether `font_ready` depends on other components (e.g., `runtime_ready`). While the task succeeded without them, this does not rule out potential dependencies in other scenarios.  
- **Prerequisite Violation:** If a future task requires `font_ready` to depend on other components, the current workflow might fail if those prerequisites are not met.  

**Alternative Explanations:**  
- The installation of `runtime_ready` and `glyph_ready` could be unrelated to the task, possibly part of a broader system state or a side effect of the installation process.  
- The success of the task might depend on the specific configuration of the work image, which could vary across instances.  

This skill emphasizes that the required output (`font_ready`) is the critical path, while other components are optional and non-essential for task completion.
</trajectory_skill>

<trajectory_skill id="CU03-R04">


### Provisional Skill: Font Installation Dependency  
**Supported Rules:**  
- Installing the `font_ready` component requires the presence of `runtime_ready` (already satisfied in this case).  
- Independent installations (e.g., `glyph_ready`, `text_ready`) can proceed in parallel without affecting the Font installation.  
- Installing components with unmet prerequisites (e.g., `pdf_ready` in this case) results in irreversible failure, voiding the image.  

**Observations Established:**  
- The trajectory confirms that `font_ready` was successfully installed after `runtime_ready` was present.  
- The failure during `pdf_ready` installation (due to a "missing_processing_prerequisite") does not invalidate the Font installation, as the task’s required output was already achieved.  
- The sequence demonstrates that prerequisites for some components (e.g., `pdf_ready`) are not explicitly defined in this context, leaving room for alternative dependencies.  

**Untested Possibility:**  
- The `pdf_ready` failure might stem from a dependency chain (e.g., requiring `layout_ready` or `export_ready`) not addressed in this trajectory.  

**Evidence Rules Out:**  
- The Font installation success directly contradicts the claim that `font_ready` cannot be installed when `runtime_ready` is present.  
- The failure of `pdf_ready` does not imply a general failure of the installation process, as other components (e.g., `glyph_ready`, `text_ready`) completed without issues.  

**Alternative Explanations:**  
- The `pdf_ready` failure could be due to a separate prerequisite (e.g., insufficient work units or a missing component in `starting_stock`).  
- The order of installation (e.g., installing `text_ready` after `font_ready`) may not affect the Font installation’s validity.
</trajectory_skill>

<trajectory_skill id="CU03-R05">


### Skill: Direct Component Installation for Required Output  
**Supported Rules**:  
- Install only the components explicitly required by the target output (e.g., `glyph_ready` requires `install_glyph`).  
- Use `inspect` to confirm prerequisites are met before installation.  
- Submit when all required outputs are ready.  

**Applicability**:  
This rule applies when the required output (e.g., `glyph_ready`) is directly achievable by installing its corresponding component (`install_glyph`). The trajectory demonstrates that installing `glyph_ready` directly succeeded without needing intermediate components like `runtime_ready`, which were installed unnecessarily in this case.  

**Unresolved Cases**:  
- **Untested Possibility**: Installing unrelated components (e.g., `runtime_ready`) might not affect the outcome but could consume work units.  
- **Alternative Explanation**: The system may allow redundant installations without voiding the image, as seen here. However, this does not establish a general rule.  

**Observations**:  
- `install_glyph` was successful after `runtime_ready` was installed, but `runtime_ready` was not a prerequisite for `glyph_ready`.  
- The submission accepted the image despite the redundant step, indicating no explicit dependency between components.  

**Conclusion**:  
Direct installation of the required component is optimal. Redundant steps may occur but do not invalidate the process. Always verify prerequisites with `inspect` before proceeding.
</trajectory_skill>

<trajectory_skill id="CU03-R06">


### Provisional Skill: Glyph Installation and Dependency Management  
**Supported Rules:**  
1. **Independent Installation of Glyph:** The `install_glyph` tool can be applied directly to the work image without requiring additional prerequisites, as evidenced by its successful execution in the trajectory. This aligns with the rule that "install only the missing components needed for required_output."  
2. **Prerequisite Sensitivity for Preview:** The failure of `install_preview` (due to a `missing_processing_prerequisite`) indicates that Preview installation depends on unobserved or unmet conditions. This does not rule out the possibility of Preview being installable in other contexts but highlights the need to verify prerequisites before attempting it.  

**Unresolved Cases:**  
- The exact prerequisite for Preview installation remains unspecified, as the trajectory terminates upon its failure. This could involve missing components (e.g., `layout_ready` or `pdf_ready`) or resource constraints (e.g., work units).  
- The success of `install_glyph` does not guarantee it is always installable without prerequisites, as the system’s rules may vary across instances.  

**Preserved Alternatives:**  
- The failure of Preview might stem from a missing component (e.g., `layout_ready`) rather than a systemic issue.  
- The single example does not establish whether Preview can or cannot be installed in other scenarios, emphasizing the need for case-specific analysis.  

**Applicability:**  
This skill applies to workflows requiring `glyph_ready` as a standalone component but warns against assuming independence for other tools like `install_preview` without explicit prerequisite validation.
</trajectory_skill>

<trajectory_skill id="CU03-R07">


### Provisional Skill: Layout Installation Dependency Chain  
**Supported Rules**:  
- **Installation Order**: To achieve `layout_ready`, the components `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` must be installed first. This sequence aligns with the observed trajectory where each step incrementally increases the `process_score`, indicating cumulative progress toward the target.  
- **Prerequisite Validation**: Installing `layout` without prior components (e.g., skipping `runtime` or `font`) would void the image, as confirmed by the irreversible failure rule. The trajectory’s success validates the necessity of the chain.  

**Untested Possibilities**:  
- **Alternative Dependencies**: Other component orders (e.g., installing `print` or `pdf` before `layout`) might also work, but this example does not confirm or rule them out.  
- **Independent Installations**: The rule permits reordering independent installations, but this case required sequential dependencies for `layout`.  

**Observations**:  
- The trajectory’s `process_score` increases with each installation, suggesting that each step contributes to the final `layout_ready` output.  
- The `submit_installation` step succeeds only after all required components (including non-obvious ones like `text_ready`) are installed, confirming their role as prerequisites.  

**Unresolved Cases**:  
- Whether `layout_ready` can be achieved without `text_ready` or other components in different contexts remains untested.  
- The exact dependency hierarchy (e.g., why `runtime` precedes `glyph`) is not explicitly defined in the rules.  

This skill applies to scenarios where `layout_ready` is the target, but alternative workflows may exist depending on the system’s hidden constraints.
</trajectory_skill>

<trajectory_skill id="CU03-R08">


### Provisional Skill: **Component Installation Order and Prerequisite Validation**

**Supported Rules:**  
1. **Install Only Required Components:** Install components explicitly needed for the target output (e.g., `layout_ready`). Avoid installing unrelated components (e.g., `raster_ready`, `preview_ready`) unless explicitly required by dependencies.  
2. **Sequential Dependency Enforcement:** Components must be installed in an order that satisfies prerequisites. For example, `layout_ready` depends on earlier components like `text_ready` and `glyph_ready` (observed in steps 1–4).  
3. **Prerequisite Validation Before Installation:** Installing a component with unmet prerequisites (e.g., `preview_ready` in step 6) voids the image and fails the task. Inspect `available_outputs` before installing to confirm all dependencies are met.  

**Applicability:**  
- Valid for work orders requiring specific outputs (e.g., `layout_ready`) with supplier-locked components.  
- Applicable when starting_stock includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- **Alternative Explanation for Preview Failure:** The `preview_ready` installation failed due to a missing prerequisite (e.g., `pdf_ready` or `print_ready`), not explicitly stated in the trajectory. This suggests potential hidden dependencies not inferred from the given data.  
- **Resource Constraints:** The remaining work units (11 → 5) decreased with each installation, but the exact impact on the failure remains unclear.  

**Evidence Rules Out:**  
- Installing non-essential components (e.g., `raster_ready`, `preview_ready`) after the target output (`layout_ready`) is achieved can trigger irreversible failures.  

**Preserved Alternatives:**  
- The `preview_ready` failure might have been avoidable by prioritizing the target output and skipping optional components.  
- The trajectory does not confirm whether `layout_ready` could have been installed earlier without installing `text_ready` or `glyph_ready`, leaving ambiguity about dependency hierarchy.  

**Action Guidance:**  
Use `inspect` to verify `available_outputs` before installing, and prioritize the target output (`layout_ready`) while avoiding unnecessary installations to prevent voiding the image.
</trajectory_skill>

<trajectory_skill id="CU03-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules**:  
1. **Dependency Chain**: Install components in the order `runtime`, `glyph`, `font`, `text`, `layout`, `pdf` to ensure all prerequisites for `pdf_ready` are met. Each step adds a component to `available_outputs`, enabling subsequent installations.  
2. **Submission Trigger**: Once `pdf_ready` is installed, submit the installation to finalize the work order.  

**Observations**:  
- The trajectory confirms that installing components sequentially (as above) leads to `pdf_ready` and successful submission.  
- Each installation step increases `available_outputs` without voiding the image, indicating no irreversible failures.  
- The final submission was accepted, validating the sequence.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not test non-sequential installations (e.g., installing `pdf` before `layout`). While the current sequence works, other orders might also succeed, but this cannot be confirmed.  
- **Prerequisite Dependencies**: The rules do not explicitly state dependencies between components (e.g., whether `layout` requires `text`). The observed success may rely on implicit compatibility rather than enforced dependencies.  

**Caveats**:  
- A single successful trajectory does not prove this sequence is the only valid path.  
- Missing components (e.g., `export_ready`, `preview_ready`) were not required for `pdf_ready`, suggesting independence in some installations.  

**Actionable Guidance**:  
Prioritize installing components in the observed order to ensure `pdf_ready` is achieved efficiently. Verify availability of required outputs before proceeding to submission.
</trajectory_skill>

<trajectory_skill id="CU03-R10">


### Skill: PDF Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing `pdf_ready` requires prerequisite components not explicitly listed in the starting stock or earlier steps.  
- **Void Rule:** Installing `pdf_ready` without meeting prerequisites voids the image and ends the order.  
- **Reorder Rule:** Independent installations (e.g., `layout_ready`, `text_ready`, or `font_ready`) may be reordered, but dependencies must be resolved before `pdf_ready`.  

**Applicability:**  
This rule applies when the target output is `pdf_ready` and the starting stock includes only `runtime_ready`. The trajectory demonstrates that installing `pdf_ready` without resolving prerequisites (e.g., `layout_ready`, `text_ready`, or others) triggers a failure.  

**Unresolved Cases:**  
- **Prerequisite Identification:** The exact components required for `pdf_ready` are not explicitly stated in the evidence. Possible candidates include `layout_ready`, `text_ready`, or others not installed in the trajectory.  
- **Work Unit Cost:** The cost of installing prerequisites (e.g., `layout_ready`) is not quantified in the example.  

**Observations:**  
- The failure in the trajectory confirms that `pdf_ready` cannot be installed without prerequisites.  
- The `install_font` step succeeded, but `install_pdf` failed, indicating that `font_ready` alone is insufficient.  
- The `runtime_ready` component was present but did not resolve the prerequisite gap.  

**Preserved Alternatives:**  
- The missing prerequisite could be `layout_ready`, `text_ready`, or another component not installed in the sequence.  
- The order of installing prerequisites (e.g., `layout` before `pdf`) may vary but must be completed before `pdf_ready`.  

**Action Guidance:**  
Before attempting `install_pdf`, verify and install all required components (e.g., `layout`, `text`, or others) to avoid voiding the image.
</trajectory_skill>

<trajectory_skill id="CU03-R11">


### Provisional Skill:  
**Install the Preview component after prerequisite components (Runtime, Font, Glyph, Raster, Screen) to achieve `preview_ready`.**  

### Observations:  
- The trajectory shows that installing `preview_ready` (step 6) was the final action before submission, which succeeded.  
- Prior steps installed `runtime_ready`, `font_ready`, `glyph_ready`, `raster_ready`, and `screen_ready` sequentially, suggesting these components may be prerequisites or dependencies for `preview_ready`.  
- The `required_output` (`preview_ready`) was explicitly targeted, and its installation was the penultimate step before submission.  

### Untested Possibilities:  
- **Alternative dependency orders**: The sequence of installing Runtime, Font, Glyph, etc., may not be strictly required. Other orders (e.g., installing Print or Export first) could also lead to success, but this is untested.  
- **Redundant components**: Some components (e.g., Raster, Screen) may not be strictly necessary for `preview_ready`, but their installation was included in the trajectory.  

### Evidence Rules Out:  
- **Installing `preview_ready` without prior components**: The trajectory does not show a case where `preview_ready` was installed before other components, and submission failed in such a scenario.  
- **Missing `preview_ready`**: The task would not have succeeded without installing `preview_ready`, as submission only occurred after its installation.  

### Resolved Cases:  
- **Single-step submission**: Submitting without installing `preview_ready` would fail, as confirmed by the trajectory’s success only after its installation.  
- **Component reuse**: Reusing already-installed components (e.g., `runtime_ready`) was allowed, as they were not reinstalled.  

### Applicability:  
This skill applies to tasks requiring `preview_ready` as the final output. It assumes that prerequisite components (Runtime, Font, Glyph, Raster, Screen) must be installed first, but their exact dependencies remain unresolved.
</trajectory_skill>

<trajectory_skill id="CU03-R12">


### Provisional Skill: Preview Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing `preview_ready` requires prerequisite components not explicitly listed in the starting stock or earlier steps.  
- **Order Rule:** Components must be installed in an order that satisfies all dependencies for `preview_ready`.  
- **Void Rule:** Attempting to install `preview_ready` without meeting prerequisites voids the image and ends the order.  

**Observations:**  
- The trajectory failed at step 4 when installing `preview_ready`, citing a `missing_processing_prerequisite`.  
- Available outputs before failure included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` (but not `layout_ready`, `print_ready`, or `export_ready`).  
- The starting stock only included `runtime_ready`, implying other components (e.g., `layout`, `print`, or `export`) were not pre-supplied.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisite for `preview_ready` is unknown (could be `layout`, `print`, or another component).  
- **Evidence Rules Out:** The existing components (`font`, `glyph`, `text`, `runtime`) alone are insufficient for `preview_ready`.  

**Alternative Explanations:**  
1. `preview_ready` might depend on `layout_ready` (not installed in the trajectory).  
2. `preview_ready` could require `print_ready` or `export_ready` (also not installed).  
3. A missing prerequisite could be a non-listed component (e.g., a hidden dependency).  

**Action Guidance:**  
- Always inspect available outputs and prerequisites before installing `preview_ready`.  
- Prioritize installing potential dependencies (e.g., `layout`, `print`, or `export`) before attempting `preview_ready`.  
- Avoid installing `preview_ready` unless all prerequisites are confirmed.
</trajectory_skill>

<trajectory_skill id="CU03-R13">


### Provisional Skill: Component Installation Sequence for Print Readiness

**Supported Rules:**  
1. **Required Output Priority:** Install the `print_ready` component directly if it is the sole required output, as it was in this case.  
2. **Independent Installations:** Reorder installations of independent components (e.g., `runtime`, `glyph`, `font`, `raster`) as needed, since their dependencies are not explicitly defined in the trajectory.  
3. **Submission Condition:** Submit only after all required outputs (e.g., `print_ready`) are installed, regardless of other components.  

**Applicability:**  
- Valid for work orders where the required output is explicitly listed (e.g., `print_ready`) and no explicit dependencies exist between components.  
- Applicable when the starting state has no pre-installed components (`starting_stock` is empty).  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The trajectory does not clarify whether components like `font_ready` or `raster_ready` are prerequisites for `print_ready`. While their installation was part of the successful sequence, this could be coincidental or based on unobserved rules.  
- **Order Flexibility:** The observed sequence (runtime → glyph → font → raster → print) worked, but other orders (e.g., installing `print` first) may also succeed. This remains untested.  

**Evidence-Ruled Out:**  
- Installing redundant components (e.g., `export_ready`, `layout_ready`) is unnecessary if the required output is `print_ready`. Their inclusion in the trajectory was likely part of a broader workflow not tied to the specific task.  

**Alternative Explanations:**  
- The success could depend on implicit rules (e.g., `print` requiring `runtime` for functionality), though this is not explicitly stated.  
- The order might align with supplier-locked release dependencies, but this is unverified.  

**Conclusion:**  
The observed sequence demonstrates that installing the required output (`print_ready`) and other components in any order (as long as they are unlocked) achieves success. However, dependencies or optimal sequences remain unconfirmed.
</trajectory_skill>

<trajectory_skill id="CU03-R14">


### Provisional Skill: Print Installation Dependency Chain  
**Supported Rules**:  
1. **Install Print** (`install_print`) requires prior installation of **Glyph**, **Font**, and **Raster** components. These components are prerequisites for the Print installation to succeed.  
2. **Independent Installations**: Components like `install_pdf` are not required for the Print task and may fail if attempted without their own prerequisites (e.g., `layout_ready`, `text_ready`, or `pdf_ready` dependencies).  
3. **Resource Management**: Installing unnecessary components (e.g., `install_pdf`) consumes work units and calls, risking premature resource exhaustion.  

**Observations**:  
- The trajectory successfully installs `print_ready` after `glyph_ready`, `font_ready`, and `raster_ready`, aligning with the required output.  
- The failed `install_pdf` attempt (step 5) was triggered by a missing prerequisite, not the Print task itself, ruling out PDF as a required component for this workflow.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `install_layout` or `install_text` be implicit prerequisites for Print? The evidence does not confirm or deny this, as the task succeeded without them.  
- **Alternative Explanation**: The failure of `install_pdf` might stem from a separate prerequisite (e.g., `layout_ready`), but this is not explicitly tied to the Print task.  

**Applicability**: This skill applies to workflows requiring `print_ready` where the dependencies `glyph_ready`, `font_ready`, and `raster_ready` are available. Avoid installing unrelated components (e.g., `pdf_ready`) unless their prerequisites are confirmed.
</trajectory_skill>

<trajectory_skill id="CU03-R15">


### Provisional Skill: Raster Installation Sequence

**Supported Rules:**  
- **Install Raster last**: The trajectory shows that installing the `install_raster` tool after `install_runtime`, `install_glyph`, and `install_font` successfully achieves the required output `raster_ready`.  
- **Independent installations allowed**: The common instructions permit reordering independent installations, and the trajectory demonstrates that non-essential components (e.g., `runtime_ready`, `glyph_ready`, `font_ready`) were installed before the required `raster_ready`.  
- **Submission triggers acceptance**: Installing `raster_ready` and submitting via `submit_installation` results in task success, as evidenced by the terminal `publication_accepted` status.  

**Observations:**  
- The initial state had no ready components.  
- Installing `runtime`, `glyph`, and `font` first did not conflict with the required `raster_ready` output.  
- The submission succeeded after `raster_ready` was installed, confirming it as the critical component for task completion.  

**Unresolved Cases:**  
- **Dependency ambiguity**: The trajectory does not clarify whether `runtime`, `glyph`, or `font` are prerequisites for `raster_ready`. The evidence neither confirms nor rules out dependencies.  
- **Redundant installations**: Installing non-required components (e.g., `runtime`) may be optional, but the trajectory shows they were included. This could indicate a valid workflow or an untested optimization.  

**Alternative Explanations:**  
- The required output `raster_ready` might have been achievable without installing `runtime`, `glyph`, or `font`.  
- The sequence of installations could be reordered without affecting success, as the tools explicitly allow independent reordering.  

**Conclusion:**  
The trajectory validates that `raster_ready` is the sole required output, but the inclusion of other components does not invalidate the workflow. This suggests that while `raster_ready` is sufficient, additional installations may be permissible but not mandatory.
</trajectory_skill>

<trajectory_skill id="CU03-R16">


### Skill: Raster Installation with Dependency Awareness  
**Supported Rules**:  
1. **Install Components in Required Order**: Install components sequentially based on dependencies inferred from the target output (`raster_ready`). The trajectory shows `glyph`, `font`, `text`, `layout`, and `raster` were installed in sequence, suggesting a dependency chain leading to `raster_ready`.  
2. **Avoid Unnecessary Installations**: Installing non-essential components (e.g., `preview`) risks voiding the image. The failure in Step 6 confirms that `preview` installation triggered a prerequisite error, likely due to missing dependencies (e.g., `preview` may require `layout` or `text` to be installed first, but this is untested).  
3. **Reuse Supplied Outputs**: The starting stock included `runtime_ready`, which was retained and reused throughout the trajectory.  

**Observations**:  
- The trajectory successfully installed `raster_ready` by sequentially installing prerequisite components (`glyph`, `font`, `text`, `layout`).  
- The failure to install `preview` (Step 6) rules out the possibility that `preview` is a required component for the task, as the target output was already achieved.  
- The `candidate_voided` status in Step 6 indicates that installing `preview` violated an implicit dependency, but the exact prerequisite remains unresolved.  

**Unresolved Cases**:  
- The dependency chain for `preview` (if any) is untested. The failure does not confirm whether `preview` requires specific components or if the installation tool itself enforces constraints.  
- The role of `runtime_ready` in enabling subsequent installations (e.g., `raster`) is implicit and unverified.  

**Applicability**: This skill applies to tasks requiring a specific output (e.g., `raster_ready`) where dependencies are inferred from the installation sequence. It emphasizes avoiding non-essential steps to prevent irreversible failures.
</trajectory_skill>

<trajectory_skill id="CU03-R17">


### Provisional Skill: Component Installation Sequence for Screen Readiness  

**Supported Rules:**  
1. **Install Prerequisites in Order:** Components must be installed in the sequence `runtime`, `glyph`, `font`, `raster`, then `screen` to achieve `screen_ready`. This order aligns with the trajectory’s success, where each step incrementally adds required outputs.  
2. **Reuse Completed Outputs:** After installing a component (e.g., `runtime_ready`), its output is reused as a prerequisite for subsequent installations (e.g., `glyph` depends on `runtime`).  
3. **Submit Only When Target Output is Ready:** The final `submit_installation` action occurs only after `screen_ready` is in `available_outputs`, ensuring the required output is fulfilled.  

**Observations:**  
- The trajectory’s success confirms that installing `runtime`, `glyph`, `font`, `raster`, and `screen` in sequence satisfies the target `screen_ready` without voiding the image.  
- Each installation step increases `process_score`, indicating incremental progress toward the goal.  

**Unresolved Cases:**  
- **Dependency Scope:** While the sequence works, the evidence does not explicitly confirm whether `runtime`, `glyph`, `font`, or `raster` are strictly required for `screen_ready` or if their installation was coincidental. Alternative explanations (e.g., independent installations) remain possible.  
- **Order Flexibility:** The trajectory’s specific sequence may not be the only valid path; other orders could theoretically work if dependencies are met, but this requires further testing.  

**Tested Possibility:**  
Installing components in the observed order does not void the image or trigger irreversible failures, validating its legality.  

**Rule Applicability:**  
This skill applies to work orders requiring `screen_ready` where starting_stock is empty, and components are supplier-locked. It assumes dependencies exist between listed components but does not define them explicitly.
</trajectory_skill>

<trajectory_skill id="CU03-R18">


### Provisional Skill: Screen Installation Dependency  
**Supported Rules:**  
- **Prerequisite Rule:** Installing `screen_ready` requires specific components not explicitly listed in the starting stock or directly installed in the trajectory.  
- **Void Condition:** Attempting to install `screen_ready` without fulfilling its prerequisites voids the image and ends the order.  
- **Independent Installations:** Components like `font_ready` or `glyph_ready` can be installed independently but do not satisfy the prerequisites for `screen_ready`.  

**Observations Established:**  
- The trajectory failed at step 4 when installing `screen_ready`, citing a `missing_processing_prerequisite`.  
- Available outputs before the failure included `font_ready`, `glyph_ready`, and `runtime_ready` (from starting stock).  
- The failure rules out `runtime_ready` as the missing prerequisite (since it was already present).  

**Untested Possibilities:**  
- The missing prerequisite could be an unlisted component (e.g., `layout_ready`, `text_ready`, or `preview_ready`).  
- The `screen_ready` installation might depend on a combination of components not explicitly identified in the trajectory.  

**Alternative Explanations Preserved:**  
- The failure might stem from an unobserved dependency chain (e.g., `layout_ready` requiring `text_ready`).  
- The `screen_ready` installation could have a hidden prerequisite not mentioned in the tool descriptions.  

**Applicability:** This skill applies to work orders requiring `screen_ready` where the trajectory includes partial installations of other components but fails at `screen_ready`. It does not establish a universal rule but highlights the necessity of verifying prerequisites before installation.
</trajectory_skill>

<trajectory_skill id="CU03-R19">


### Provisional Skill: Text Installation Dependency Sequence  
**Supported Rules:**  
- **Install Text after Font, Glyph, and Runtime** (observed in this trajectory).  
- **Install only missing components** required for `text_ready` (no redundant steps).  
- **Submission requires all requested outputs** (confirmed by successful acceptance).  

**Applicability:**  
This sequence applies to work orders requiring `text_ready` where dependencies like `font_ready`, `glyph_ready`, and `runtime_ready` are present. However, the order of independent installations (e.g., `install_font` before `install_text`) is not universally mandated by the rules.  

**Unresolved Cases:**  
- **Alternative installation orders** (e.g., installing `install_text` before `install_font`) may still produce `text_ready`, but this trajectory does not test such scenarios.  
- **Missing prerequisites** (e.g., installing `install_text` without `font_ready`) would void the image, but this case does not explore such invalid paths.  

**Observed Steps:**  
1. `install_runtime` → `runtime_ready` (step 1).  
2. `install_glyph` → `glyph_ready` (step 2).  
3. `install_font` → `font_ready` (step 3).  
4. `install_text` → `text_ready` (step 4).  
5. `submit_installation` (step 5).  

**Conclusion:**  
The trajectory demonstrates a valid path to `text_ready`, but does not confirm whether dependencies like `font_ready` or `glyph_ready` are strictly required. The skill is provisional and context-dependent.
</trajectory_skill>

<trajectory_skill id="CU03-R20">


### Provisional Skill: Text Installation Dependency Chain  
**Supported Rules**:  
1. **Sequential Installation**: Install `glyph_ready`, then `font_ready`, then `text_ready` in sequence to achieve the required output `text_ready`. This chain aligns with the observed success in steps 1–3, where each component's installation builds on the prior.  
2. **Prerequisite Awareness**: Avoid installing components unrelated to the target output (e.g., `screen_ready`). The failure in step 4 (installing `screen`) demonstrates that unneeded installations risk voiding the image due to missing prerequisites.  
3. **Resource Management**: Use remaining work units efficiently. Installing three components consumes 3 work units (from 11 to 8), leaving sufficient units for submission.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `text_ready` be achieved without `glyph_ready` or `font_ready`? The evidence does not confirm or deny this, as the trajectory only tests the sequence including all three.  
- **Prerequisite Ambiguity**: The failure in step 4 may stem from missing dependencies for `screen_ready` (e.g., `layout_ready` or `preview_ready`), but the task’s scope does not require these, so their absence is irrelevant to the text installation goal.  

**Observations**:  
- `text_ready` is successfully produced after installing `glyph`, `font`, and `text` components.  
- Installing `screen` triggers a void due to unmet prerequisites, illustrating the risk of adding unnecessary components.  
- The trajectory rules out the possibility of achieving `text_ready` without the prior three installations, as the sequence is the only tested path to success.  

**Applicability**: This skill applies to work orders requiring `text_ready` where `runtime_ready` is pre-installed. It assumes no additional dependencies beyond the tested chain.
</trajectory_skill>