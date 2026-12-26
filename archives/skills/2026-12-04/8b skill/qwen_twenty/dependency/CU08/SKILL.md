<trajectory_skill id="CU08-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness

**Supported Rules:**  
1. **Component Dependency Order:** Install components in the sequence `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, and finally `export` to achieve `export_ready`. This order was observed in a successful trajectory where all steps completed without irreversible failures.  
2. **Prerequisite Reuse:** Reuse supplied outputs (e.g., `runtime_ready` from `starting_stock`) and avoid redundant installations.  
3. **Submission Condition:** Submit only when `export_ready` is explicitly produced, as the required output is `export_ready`.  

**Applicability:**  
- This sequence applies to work orders requiring `export_ready` as the sole output, assuming no explicit dependencies between components.  
- The observed steps suggest that installing non-`export` components may be part of a broader workflow, but their necessity for `export_ready` is untested.  

**Unresolved Cases:**  
- **Dependency Uncertainty:** The trajectory does not confirm whether `glyph`, `font`, `text`, `layout`, `raster`, or `pdf` are prerequisites for `export_ready`. Their installation could be coincidental or part of an implicit dependency chain.  
- **Alternative Paths:** Other sequences (e.g., skipping `pdf` or `raster`) may also yield success, but this requires further testing.  

**Evidence-Ruled Out:**  
- Installing `export` without prior components does not void the image in this case, as the trajectory shows success after installing `export` last.  
- The `starting_stock` (`runtime_ready`) is not a prerequisite for `export_ready`, as `export` was installed independently.  

**Preserved Alternatives:**  
- The observed sequence may be a valid path, but other installation orders (e.g., prioritizing `layout` or `pdf`) could also work.  
- The `export` component might require additional components not listed in the trajectory, but this is not confirmed.  

This skill is provisional and should be validated against additional trajectories to confirm dependency rules.
</trajectory_skill>

<trajectory_skill id="CU08-R02">


### Skill: Export Installation Dependency on Layout Component  
**Supported Rules:**  
- **Install Export** requires **layout_ready** as a prerequisite (untested possibility).  
- **Missing prerequisites** during installation void the image and end the order.  
- **Independent installations** (e.g., font, text) do not satisfy export dependencies.  

**Observations:**  
- The trajectory failed when installing `export_ready` due to a "missing_processing_prerequisite" error.  
- At the time of the failed install, available outputs included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but **layout_ready** was absent.  
- The error rules out dependencies already present (font, glyph, runtime, text) as the cause.  

**Unresolved Cases:**  
- The exact prerequisite for `export_ready` is unspecified in the tool description.  
- **layout_ready** is a plausible missing component, but this remains untested without explicit confirmation.  
- Other components (e.g., `pdf_ready`, `preview_ready`) were not installed, so their role is indeterminate.  

**Applicability:**  
- This rule applies to workflows requiring `export_ready`, emphasizing the need to verify prerequisites before installation.  
- **Do not assume** dependencies are satisfied unless explicitly confirmed by inspection or tool documentation.  

**Note:** A single failure does not confirm or deny dependencies; further testing is required.
</trajectory_skill>

<trajectory_skill id="CU08-R03">


### Provisional Skill: Dependency-Driven Component Installation for Font Readiness  

**Supported Rules:**  
1. **Sequential Dependency Installation:** To achieve `font_ready`, prerequisite components (`runtime_ready`, `glyph_ready`) must be installed first. This aligns with the observed trajectory where `install_runtime` (step 1) and `install_glyph` (step 2) precede `install_font` (step 3).  
2. **Minimal Component Installation:** Only missing components required for the target output (`font_ready`) are installed. The trajectory avoids installing unrelated components (e.g., `export_ready`, `preview_ready`) despite their availability in `available_outputs`.  
3. **Submission Condition:** `submit_installation` is valid only when all requested outputs (`font_ready`) are ready, as confirmed by the terminal `publication_accepted` status.  

**Unresolved Cases:**  
- **Dependency Order Flexibility:** While `runtime_ready` and `glyph_ready` were installed in sequence, the evidence does not confirm whether swapping their order would still succeed. This remains an untested possibility.  
- **Hidden Dependencies:** The trajectory assumes `font_ready` depends solely on `runtime_ready` and `glyph_ready`. Alternative explanations (e.g., `layout_ready` or `text_ready` as hidden prerequisites) are not ruled out, though no evidence supports them.  

**Observations:**  
- The successful installation of `font_ready` required prior installation of `runtime_ready` and `glyph_ready`, establishing a dependency chain.  
- The workflow adheres to the rule of reusing supplied outputs and avoiding redundant installations.  
- The submission was valid because `font_ready` was the sole required output, and no irreversible failures occurred.  

**Note:** This skill applies to cases where explicit dependencies are required for a target component. It does not generalize to scenarios with unobserved dependencies or alternative installation orders.
</trajectory_skill>

<trajectory_skill id="CU08-R04">


### Skill: Dependency-Aware Component Installation  
**Supported Rules**:  
1. **Install Required Components First**: Prioritize installing the target component (`font_ready`) before non-essential ones (e.g., `pdf_ready`). The trajectory shows `font_ready` was successfully installed, but attempting to install `pdf_ready` later triggered a failure due to unmet prerequisites.  
2. **Prerequisite Validation**: Ensure all prerequisites for a component are met before installation. For example, `pdf_ready` may depend on components not installed in this case (e.g., `layout_ready` or `raster_ready`).  
3. **Avoid Redundant Installations**: Installing components not required for the task (e.g., `text_ready`, `preview_ready`) may consume work units or create dependencies that invalidate the image.  

**Applicability**:  
- Valid for workflows where the target output is explicitly defined (e.g., `font_ready`).  
- Applicable when starting stock includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases**:  
- **Untested Possibility**: The failure during `pdf_ready` installation might stem from a missing prerequisite (e.g., `layout_ready`), but the trajectory does not confirm this.  
- **Ruled Out**: The `font_ready` installation was successful, so its prerequisites (e.g., `runtime_ready`) were already met.  

**Preserved Alternatives**:  
- The `pdf_ready` failure could be due to a missing dependency or an invalid installation sequence.  
- The `text_ready` installation may or may not be necessary for the task, as the required output (`font_ready`) was achieved independently.  

**Observations**:  
- `font_ready` was installed successfully after `glyph_ready` and `runtime_ready`, indicating those components were prerequisites.  
- The task failed due to a void caused by `pdf_ready` installation, highlighting the risk of adding non-essential components.
</trajectory_skill>

<trajectory_skill id="CU08-R05">


### Provisional Skill:  
**Install runtime before glyph when required_output is glyph_ready.**  

#### Observations:  
1. **Dependency Inference**: The trajectory shows `install_runtime` (producing `runtime_ready`) was installed before `install_glyph` (producing `glyph_ready`). This suggests a potential dependency chain where runtime is a prerequisite for glyph installation.  
2. **Success Validation**: The sequence led to a successful submission (`publication_accepted`), implying that the order of installation (runtime → glyph) was valid in this context.  
3. **Untested Possibilities**:  
   - **Alternative Order**: Glyph might be installed without runtime in other scenarios (e.g., if runtime is not a strict dependency).  
   - **Missing Prerequisites**: Installing glyph without runtime could fail, but this case does not confirm or deny it.  
4. **Evidence Rules Out**:  
   - Installing glyph without runtime (or other components) would void the image, but this case did not attempt such a path.  

#### Applicability:  
This rule applies specifically to the observed case where `glyph_ready` is the required output. It does not establish a universal "always" rule, as other work orders may have different dependencies.  

#### Unresolved Cases:  
- Whether runtime is a mandatory dependency for glyph in all contexts.  
- Alternative paths (e.g., installing other components like font or text) that might also satisfy the required output.  

This skill preserves the observed sequence while acknowledging potential variations in other scenarios.
</trajectory_skill>

<trajectory_skill id="CU08-R06">


### Provisional Skill: Prerequisite Validation for Print Installation  
**Supported Rules**:  
- **Install Print Only After Prerequisites Are Met**: The evidence shows that attempting to install `print_ready` without its prerequisite(s) results in a failure (`missing_processing_prerequisite`). This rules out installing `print_ready` without first fulfilling its dependencies.  
- **Independent Installations May Be Reordered**: Components like `font_ready`, `text_ready`, or `screen_ready` can be installed in parallel or reordered, as their installation did not trigger failures in this trajectory.  

**Unresolved Cases**:  
- **Unknown Prerequisite for Print**: The trajectory does not specify which component(s) are required for `print_ready`. While the failure indicates a missing prerequisite, the exact dependency remains untested.  
- **Prerequisite Availability**: The starting_stock included `runtime_ready`, but no other components were explicitly listed as prerequisites for `print_ready`. This leaves ambiguity about whether `print_ready` depends on an unlisted component (e.g., `layout_ready` or `export_ready`).  

**Observations**:  
- Installing `glyph_ready`, `font_ready`, `text_ready`, and `screen_ready` succeeded without prerequisites, suggesting these components have no hidden dependencies in this context.  
- The failure during `install_print` confirms that `print_ready` requires at least one unmet prerequisite, which could be a component not installed (e.g., `layout_ready`) or a resource constraint (e.g., work units).  

**Alternative Explanations**:  
- The prerequisite might be a component not listed in the tools (e.g., `layout_ready` or `export_ready`).  
- The prerequisite could involve resource constraints (e.g., insufficient work units) rather than a missing component.  

**Applicability**: This skill applies to any work order requiring `print_ready`, emphasizing the need to verify dependencies before installation. The example does not establish a universal rule but highlights the necessity of prerequisite checks.
</trajectory_skill>

<trajectory_skill id="CU08-R07">


### Provisional Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install components in the sequence `runtime`, `glyph`, `font`, `text`, then `layout` to ensure all prerequisites for `layout_ready` are met. This order aligns with the observed trajectory where each step incrementally adds required outputs without voiding the image.  
2. **Independent Reordering**: If components are independent (e.g., `export`, `preview`, or `print`), they may be installed in any order, but this trajectory validates a specific sequence for `layout_ready`.  
3. **Submission Condition**: Submit only when `layout_ready` is in `available_outputs` and all other required outputs (e.g., `font_ready`, `text_ready`) are present.  

**Observations**:  
- The trajectory confirms that installing `runtime`, `glyph`, `font`, `text`, and `layout` sequentially produces the necessary outputs (`runtime_ready`, `glyph_ready`, etc.) without voiding the image.  
- The final submission succeeds when `layout_ready` is available, validating the sequence as a valid path to completion.  

**Unresolved Cases**:  
- **Alternative Orders**: While the trajectory shows one valid sequence, other orders (e.g., installing `layout` before `text`) might also work if dependencies are independent. However, this case does not test such possibilities.  
- **Prerequisite Conflicts**: The evidence does not explicitly confirm whether `layout` depends on `text` or `font`; the success of the observed sequence assumes implicit compatibility.  

**Caveat**: This skill applies to the specific scenario where `layout_ready` is the target. Other workflows may require different sequences or additional components.
</trajectory_skill>

<trajectory_skill id="CU08-R08">


### Provisional Skill: **Targeted Component Installation and Timely Submission**

#### **Supported Rules**  
1. **Install Only Required Components**: Install components strictly necessary for the `required_output` (e.g., `layout_ready` in this case). Avoid installing unrelated components (e.g., `export_ready`, `screen_ready`) unless explicitly required.  
2. **Prerequisite Awareness**: Ensure all prerequisites for a component are met before installation. For example, installing `layout_ready` may depend on prior installations like `text_ready` or `font_ready`, as observed in the trajectory.  
3. **Submit Immediately Upon Completion**: Once the `required_output` is achieved (e.g., `layout_ready` in step 4), submit the installation to avoid unnecessary steps that could introduce dependencies or resource conflicts (e.g., the failed `install_export` in step 6).  

#### **Observations**  
- The trajectory successfully achieved `layout_ready` by step 4, but continued installing unrelated components (`screen_ready`, `export_ready`), leading to a failure due to a missing prerequisite for `export_ready`.  
- The initial `runtime_ready` in `starting_stock` was reused, indicating that pre-existing components can be leveraged to reduce work units.  

#### **Unresolved Cases**  
- **Untested Possibility**: Could `export_ready` have a hidden dependency (e.g., `preview_ready` or `raster_ready`) that was not explicitly listed in the rules? The evidence rules out this possibility because the failure was explicitly tied to a "missing_processing_prerequisite," but the exact missing component remains unspecified.  
- **Alternative Explanation**: The failure might stem from overinstalling components, which consumes work units and introduces conflicts, even if individual installations (e.g., `install_layout`) were valid.  

#### **Applicability**  
This skill applies to work orders where the `required_output` is singular and non-overlapping with other components. It emphasizes minimizing steps to avoid unintended side effects while adhering to prerequisite constraints.
</trajectory_skill>

<trajectory_skill id="CU08-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules**:  
1. **Dependency Chain**: Install components in the order `runtime → glyph → font → text → layout → raster → pdf` to ensure all prerequisites for `pdf_ready` are met. This sequence aligns with the observed trajectory where each step added a component without voiding the image.  
2. **Submission Condition**: Submit only after all required outputs (including indirectly dependent components) are installed. The trajectory shows submission occurred after `pdf_ready` and all prior components were active.  

**Applicability**:  
- Valid for work orders requiring `pdf_ready` where starting_stock is empty.  
- Assumes components are interdependent (e.g., `pdf` depends on `layout`, which depends on `text`, etc.), though this is inferred from the observed sequence.  

**Unresolved Cases**:  
- **Alternative Order**: The evidence does not rule out other installation sequences (e.g., installing `print` or `export` first).  
- **Optional Components**: The trajectory installed components beyond `pdf_ready`, but the rules do not clarify whether some are strictly required or optional.  

**Evidence Rules Out**:  
- Installing `pdf` before its prerequisites (e.g., `layout`, `text`) would void the image, as seen in the single-use constraint.  

**Preserved Alternatives**:  
- The success of this sequence does not confirm it is the only valid path, but it is a confirmed working method for this instance.
</trajectory_skill>

<trajectory_skill id="CU08-R10">


### Provisional Skill:  
**Prerequisite Dependency for PDF Installation**  
- **Supported Rule**: Installing `pdf_ready` requires prior installation of components not explicitly listed in the trajectory (e.g., `layout_ready`, `text_ready`, or others).  
- **Applicability**: This rule applies when `install_pdf` fails due to a `missing_processing_prerequisite` error, as observed in the trajectory.  
- **Unresolved Cases**: The exact prerequisites for `pdf_ready` are not definitively identified in the evidence. Alternative explanations include dependencies on components like `layout`, `text`, or `runtime` (though `runtime` was already present).  

### Observations:  
1. **Failure Cause**: The `install_pdf` step failed because a prerequisite was missing, as indicated by the `missing_processing_prerequisite` error.  
2. **Ruled Out**: The trajectory confirms that installing `pdf_ready` without fulfilling its dependencies (e.g., `layout_ready`, `text_ready`, or others) results in failure.  
3. **Untested Possibilities**:  
   - The specific prerequisite(s) required for `pdf_ready` remain unconfirmed.  
   - Alternative workflows (e.g., installing `layout` or `text` before `pdf`) could resolve the issue but are not validated here.  

### Key Constraints:  
- **Single Example Limitation**: This failure does not establish a universal rule; other workflows might succeed with different prerequisites.  
- **Preserved Alternatives**: The evidence does not eliminate the possibility that `layout`, `text`, or other components are required for `pdf_ready`.  

This skill emphasizes the necessity of verifying prerequisite dependencies before attempting critical installations like `pdf_ready`, while acknowledging the ambiguity of exact requirements.
</trajectory_skill>

<trajectory_skill id="CU08-R11">


### Provisional Skill: **Install Required Output Directly**

#### **Supported Rules**  
1. **Minimal Installation**: To achieve a required output (e.g., `preview_ready`), install only the component that directly produces the required output.  
   - **Applicability**: When the required output is explicitly listed (e.g., `preview_ready`), installing the corresponding tool (`install_preview`) suffices.  
   - **Observation**: In the trajectory, `preview_ready` was achieved by installing `install_preview` as the final step, with no explicit dependency on other components.  

2. **Independent Installations**: Non-required components can be installed in any order, but they are not prerequisites for the required output.  
   - **Applicability**: If the required output is achieved, other components (e.g., `runtime_ready`, `font_ready`) can be installed independently, though their installation is not mandated by the task.  
   - **Observation**: The trajectory included unnecessary steps (e.g., installing `runtime`, `font`, `text`) but still succeeded. However, the task success depends solely on the required output (`preview_ready`).  

3. **Submission Condition**: Submit the installation only when the required output is ready.  
   - **Applicability**: Submission ends the task and is valid only if all requested outputs (e.g., `preview_ready`) are completed.  
   - **Observation**: The final `submit_installation` step was valid because `preview_ready` was already produced.  

#### **Unresolved Cases**  
- **Dependency Ambiguity**: The trajectory installs unrelated components (e.g., `runtime`, `font`) before `preview`. While the task succeeded, this may suggest hidden dependencies not explicitly stated in the rules. However, the evidence does not confirm such dependencies, so they remain untested.  
- **Work Unit Cost**: Installing unnecessary components consumes work units, but the task outcome was unaffected. This implies that non-critical installations are permitted but not optimal.  

#### **Key Distinction**  
- **Valid**: Installing `preview_ready` directly achieves the goal.  
- **Invalid**: Installing redundant components (e.g., `runtime`, `font`) is not required but does not invalidate the task.  

This skill prioritizes efficiency by focusing on the required output while acknowledging that additional installations may occur without affecting task success.
</trajectory_skill>

<trajectory_skill id="CU08-R12">


### Provisional Skill: Preview Installation Dependency  
**Supported Rule:** Installing the `preview_ready` component requires prerequisite components to be installed first.  
**Applicability:** This rule applies when attempting to install `preview_ready` in a work order where the available outputs do not include all required dependencies.  
**Observed Evidence:**  
- Step 4 failed with `missing_processing_prerequisite` after installing `glyph`, `font`, and `text` components.  
- Available outputs before failure: `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready` (missing potential dependencies like `layout_ready` or `export_ready`).  
**Unresolved Cases:**  
- The exact prerequisites for `preview_ready` are not explicitly defined in the tools, leaving ambiguity about which components are required.  
- The failure could stem from missing dependencies (e.g., `layout_ready`) or incompatible component interactions.  
**Alternative Explanations:**  
- The `preview_ready` installation might require additional components not listed in the tools (e.g., `raster_ready` or `screen_ready`).  
- The failure might be due to resource constraints (e.g., insufficient work units) rather than missing prerequisites.  
**Caveat:** This rule is provisional and applies only to the observed case; further testing is needed to confirm dependencies for `preview_ready`.
</trajectory_skill>

<trajectory_skill id="CU08-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness

**Supported Rules:**  
1. **Prerequisite Dependency Chain:** Install components in the order `runtime → glyph → font → text → layout → raster → print` to ensure no irreversible failures. Each step builds on prior installations, avoiding voided images.  
2. **Resource Management:** Use remaining work units strategically, as each installation costs 1 unit. The trajectory demonstrates that 7 installations (costing 7 units) leave 4 units for submission.  
3. **Submission Condition:** Submit only when `print_ready` is in `available_outputs` and all prerequisites (e.g., `layout_ready`, `text_ready`) are met.  

**Observations Establish:**  
- The sequence of installations in this case avoided voiding the image, confirming that the order was valid for this instance.  
- `print_ready` became available after installing `raster`, implying a dependency chain where `print` requires prior components (e.g., `layout`, `text`, `raster`).  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out other installation sequences (e.g., installing `layout` before `text`). This trajectory only validates one valid path.  
- **Component Dependencies:** The exact dependencies between components (e.g., why `raster` precedes `print`) are not explicitly defined in the rules, leaving room for alternative interpretations.  

**Untested Possibility:**  
Installing `print` earlier without completing the full chain might void the image, but this case does not test that scenario.  

**Caveat:**  
This skill applies to this instance’s conditions. A different work order with varying starting_stock or required_output may require adjustments.
</trajectory_skill>

<trajectory_skill id="CU08-R14">


### Provisional Skill: **Dependency on Layout for Print Installation**

**Supported Rules:**  
- **Install `print_ready` requires `layout_ready` to be installed first.**  
  - Observed failure in step 5 (`install_print`) occurred after installing `screen_ready`, `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready` but **without `layout_ready`**. The system voided the candidate due to a missing prerequisite, indicating `layout_ready` is implicitly required for `print_ready`.  

**Applicability:**  
- This rule applies when the target output is `print_ready` and the installation sequence omits `layout_ready`.  
- The rule is **conditional** on the presence of `layout_ready` as a prerequisite for `print_ready`, based on this instance.  

**Unresolved Cases:**  
- **Alternative dependency:** The failure could stem from an unobserved prerequisite (e.g., `pdf_ready` or `preview_ready`). However, the evidence rules out other components in this trajectory.  
- **Order independence:** The rule does not confirm whether `layout_ready` is strictly necessary or if other components (e.g., `text_ready`) could suffice in different contexts.  

**Caveats:**  
- A single failure does not establish a universal "always" rule. Further testing is required to validate if `layout_ready` is universally required or context-specific.  
- The trajectory does not include `layout_ready` installation, so this rule is provisional and must be verified in other instances.  

**Observations:**  
- Step 5 failure confirms that missing `layout_ready` leads to voiding the `print_ready` installation attempt.  
- No other components in the available outputs (`font_ready`, `glyph_ready`, `screen_ready`, `text_ready`, `runtime_ready`) were identified as prerequisites for `print_ready` in this case.  

This skill emphasizes the necessity of verifying dependencies (e.g., `layout_ready`) before attempting to install `print_ready`, while acknowledging the possibility of alternative explanations.
</trajectory_skill>

<trajectory_skill id="CU08-R15">


### Provisional Skill: Sequential Component Installation for Raster Readiness  
**Supported Rules**:  
1. **Dependency Chain**: Install components in the order `runtime → glyph → font → text → layout → raster` to ensure prerequisites are met before final submission.  
2. **Single-Use Installation**: Each component must be installed exactly once; reinstallation or skipping steps voids the image.  
3. **Submission Condition**: All required outputs (including `raster_ready`) must be available before calling `submit_installation`.  

**Observed Validations**:  
- The trajectory confirms that installing `raster_ready` after `layout_ready` and other components (even though not explicitly dependent) was accepted as valid.  
- The sequence avoids irreversible failures, suggesting the order aligns with implicit dependencies (e.g., `layout` may require `text` or `font`).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out installing `raster` earlier or reordering components (e.g., `font` before `glyph`).  
- **Prerequisite Scope**: It is unclear if `layout` or `text` are strictly required for `raster` or if their installation was coincidental.  

**Tested Possibility**:  
- Installing `raster` after `layout` and other components works, but this does not confirm it is the only valid sequence.  

**Rule Applicability**:  
- The observed steps support the dependency chain but do not generalize to all scenarios. Independent installations may still be reordered without failure.
</trajectory_skill>

<trajectory_skill id="CU08-R16">


### Provisional Skill: Component Installation Order and Prerequisite Validation  
**Supported Rules:**  
1. **Required Output Priority:** The target output (e.g., `raster_ready`) must be explicitly installed, as its absence directly causes task failure.  
2. **Prerequisite Dependency Check:** Installing components with unmet prerequisites (e.g., `pdf_ready` in the trajectory) triggers irreversible failure, necessitating validation of dependencies before installation.  
3. **Independent Installations:** Non-conflicting components (e.g., `font_ready`, `text_ready`) can be installed in parallel or reordered, but the required output must be addressed first.  

**Applicability:**  
- Applies to work orders requiring specific outputs (e.g., `raster_ready`) with supplier-locked components.  
- Valid when starting_stock includes partial components (e.g., `runtime_ready`) and prerequisites for other tools (e.g., `pdf_ready`) are not explicitly stated.  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing `raster_ready` before `pdf_ready` have avoided the prerequisite failure?  
- **Ruled Out:** The failure in step 6 (PDF installation) was due to a missing prerequisite, not the absence of `raster_ready`, as `raster_ready` was never installed.  

**Alternative Explanations:**  
- The PDF failure might have been caused by an unobserved prerequisite (e.g., `layout_ready` or `screen_ready`), but the task failure was definitively due to the uninstalled `raster_ready`.  
- Reordering installations to prioritize `raster_ready` could resolve the task, but this requires testing.  

**Observations:**  
- The trajectory demonstrates that installing non-target components (e.g., `font`, `glyph`, `layout`) does not fulfill the required output (`raster_ready`).  
- Prerequisite failures (e.g., step 6) are irreversible and end the task, emphasizing the need to validate dependencies before installation.
</trajectory_skill>

<trajectory_skill id="CU08-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules:**  
1. **Prerequisite Order**: Install `runtime`, `glyph`, `font`, `text`, and `screen` in sequence to achieve `screen_ready`. This order aligns with the observed trajectory where each step builds on prior installations, incrementally expanding `available_outputs` without voiding the image.  
2. **Minimal Installation**: Only install components explicitly required for the target output (`screen_ready`). The trajectory avoids redundant steps (e.g., no unnecessary installations like `export_ready` or `layout_ready`).  
3. **Submission Timing**: Submit only when all required outputs (`screen_ready`) are present. The final step (`submit_installation`) succeeds after `screen_ready` is added.  

**Unresolved Cases:**  
- **Dependency Verification**: The evidence does not confirm whether `runtime`, `glyph`, `font`, or `text` are prerequisites for `screen_ready`. The observed success could arise from independent installations or hidden dependencies.  
- **Alternative Sequences**: Other installation orders (e.g., installing `screen` earlier) might also work if prerequisites are met, but this is untested. The trajectory’s success does not rule out alternative valid sequences.  

**Evidence Rules Out:**  
- Installing `screen` before `runtime` or other components would void the image (as per the "missing prerequisite" rule), but this was not tested in the trajectory.  
- Reusing unready outputs (e.g., installing `export_ready` prematurely) would fail, but such actions were not attempted here.  

**Preserved Alternatives:**  
- The sequence could be optimized further (e.g., parallelizing non-conflicting installations).  
- The target output (`screen_ready`) might depend on external factors not observed (e.g., system-specific configurations).  

This skill applies to cases where the required output is a single component (`screen_ready`), and the trajectory demonstrates a valid path to completion.
</trajectory_skill>

<trajectory_skill id="CU08-R18">


### Provisional Skill: Screen Installation Prerequisites  
**Supported Rules:**  
- Installing the `screen_ready` component requires specific prerequisites not explicitly listed in the starting stock or directly installed steps.  
- The failure to install `screen_ready` in this case was due to a **missing processing prerequisite**, which could be inferred to involve components like `layout_ready`, `text_ready`, or others not yet installed.  
- The sequence of installing `glyph_ready`, `font_ready`, and then `screen_ready` failed because the dependency chain was incomplete.  

**Applicability:**  
- This rule applies when the target output (e.g., `screen_ready`) depends on components not explicitly stated in the starting stock or directly installed steps.  
- It is relevant for workflows requiring multiple components (e.g., `layout`, `text`, or `preview`) to be installed before `screen_ready`.  

**Unresolved Cases:**  
- The exact prerequisite for `screen_ready` is not definitively identified in this trajectory. Alternative explanations include missing components like `layout_ready`, `text_ready`, or a dependency on `runtime_ready` (already present).  
- The failure could also stem from an untested interaction between installed components (e.g., `font_ready` and `glyph_ready`) and `screen_ready`.  

**Preserved Alternatives:**  
- The prerequisite might involve a component not listed in the tools (e.g., a hidden dependency).  
- The failure could result from an irreparable state caused by prior actions (e.g., `install_glyph` or `install_font` altering the image state).  

**Note:** This skill cannot establish an "always" or "never" rule, as single examples do not validate universal dependencies.
</trajectory_skill>

<trajectory_skill id="CU08-R19">


### Skill: Text Installation Workflow  
**Supported Rules**:  
1. **Component Dependencies**: Install required components (`font_ready`, `glyph_ready`, `runtime_ready`) before `text_ready` to ensure prerequisites are met.  
2. **Order Flexibility**: Independent installations (e.g., `runtime`, `font`, `glyph`) can be reordered as long as all dependencies for `text_ready` are fulfilled.  
3. **Single-Use Installation**: Installing a component already present or missing prerequisites voids the image, so steps must verify availability via `inspect` (implied by observation logs).  
4. **Submission Condition**: Submit only when `text_ready` is in `available_outputs` and all resources (work units, calls) are sufficient.  

**Observations**:  
- The trajectory installs `runtime`, `glyph`, `font`, then `text`, achieving `text_ready` with 7 work units remaining.  
- No irreversible failures, and submission was accepted, confirming the sequence works.  

**Unresolved Cases**:  
- **Alternative Dependencies**: Could `text_ready` require additional components (e.g., `layout_ready` or `preview_ready`) not tested here? The evidence rules out this possibility for the given task.  
- **Order Irrelevance**: While the example uses a specific sequence, the rules allow reordering independent installations (e.g., `font` before `glyph`).  

**Preserved Alternatives**:  
- Other valid sequences (e.g., `font`, `runtime`, `text`) might work if dependencies are met.  
- Untested components (e.g., `pdf_ready`, `print_ready`) are irrelevant to the task and not required.
</trajectory_skill>

<trajectory_skill id="CU08-R20">


### Skill: Text Installation Sequence and Prerequisite Management

**Supported Rules:**  
1. **Required Output Dependency:** The `text_ready` output depends on prior installations of `font_ready` and `glyph_ready`. Installing these components in sequence ensures the prerequisite chain is met.  
2. **Single-Use Installation:** Installing unnecessary components (e.g., `raster`) after completing the required output (`text_ready`) risks voiding the image due to missing prerequisites, even if the target output is already achieved.  
3. **Resource Constraints:** Each installation consumes work units, and exceeding available units (e.g., installing `raster` when work units are insufficient) can trigger irreversible failures.  

**Applicability:**  
- Valid for tasks requiring `text_ready` as the sole output.  
- Applicable when starting_stock includes `runtime_ready` (a prerequisite for most components).  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing `layout_ready` or `preview_ready` before `text_ready` affect the outcome? The evidence does not address this.  
- **Rule Limitation:** The failure in this case was caused by an extraneous installation (`raster`), not the main task completion. This does not establish a "never install X" rule but highlights the risk of redundant steps.  

**Observations:**  
- `text_ready` was successfully produced after `font_ready` and `glyph_ready`.  
- The task failed due to an unrelated installation attempt (`raster`), not the absence of `text_ready`.  
- Work units decreased predictably with each installation, confirming resource consumption.  

**Preserved Alternatives:**  
- The sequence `glyph → font → text` is optimal, but other valid sequences (e.g., `font → glyph → text`) might also work.  
- The failure could have been avoided by stopping after `text_ready` and submitting, rather than proceeding to `raster`.
</trajectory_skill>