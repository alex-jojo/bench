<trajectory_skill id="CU05-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules**:  
1. **Dependency Chain**: To achieve `export_ready`, install components in the order: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`. This sequence ensures all prerequisites are met for the final installation.  
2. **Single-Use Installation**: Installing a component that is already ready or missing prerequisites voids the image, so steps must be executed in a valid order.  
3. **Resource Management**: Each installation consumes 1 work unit, and submission requires all requested outputs (`export_ready`) to be present.  

**Observations**:  
- The trajectory successfully installs `export_ready` after sequentially installing six other components, with no irreversible failures.  
- The final submission was accepted, confirming the sequence works for this case.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The evidence does not confirm whether the listed components are strictly required or if other sequences could also achieve `export_ready`.  
- **Generalization**: This sequence may not apply to other work orders with different required outputs (e.g., `print_ready` or `preview_ready`).  

**Untested Possibility**:  
- Other component installation orders (e.g., skipping `pdf` or `layout`) might still produce `export_ready`, but this case does not validate or rule out such alternatives.  

**Conclusion**:  
The observed trajectory demonstrates a valid path to `export_ready`, but the rules are not universally applicable. Further testing is needed to confirm dependencies or alternative workflows.
</trajectory_skill>

<trajectory_skill id="CU05-R02">


### Provisional Skill: Export Installation Dependency  
**Supported Rule**: Installing the `export_ready` component requires the `layout_ready` component to be installed first.  
**Applicability**: This rule applies when attempting to install `export_ready` in an environment where `layout_ready` is not already present.  
**Observations**:  
- The trajectory failed during `install_export` with a `missing_processing_prerequisite` error.  
- At the time of failure, `layout_ready` was not in `available_outputs` (only `font_ready`, `glyph_ready`, and `runtime_ready` were present).  
- The failure rules out the possibility that `export_ready` could be installed independently of `layout_ready` in this context.  

**Unresolved Cases**:  
- Alternative dependencies (e.g., `text_ready`, `raster_ready`, or others) might also be required, but the evidence does not confirm or refute this.  
- The exact prerequisite for `export_ready` remains undetermined without further testing.  

**Note**: This rule is not universally applicable (e.g., other workflows might install `export_ready` without `layout_ready`), but the observed failure in this instance supports the necessity of `layout_ready` as a prerequisite.
</trajectory_skill>

<trajectory_skill id="CU05-R03">


### Provisional Skill: Font Installation via Direct Component Deployment

**Supported Rules:**  
1. **Direct Installation Rule**: Installing the `install_font` tool directly produces `font_ready`, fulfilling the required output for the task.  
2. **Independent Installation Order**: Components like `runtime` or `glyph` can be installed in any order, as their installation does not invalidate the workflow or prevent submission.  
3. **Prerequisite Ambiguity**: The trajectory does not confirm whether `runtime` or `glyph` are prerequisites for `font`. Their installation may be independent or optional.  

**Observations Established:**  
- The trajectory demonstrates that `font_ready` is achieved by installing `install_font` alone, without requiring prior installation of other components.  
- Installing `runtime` and `glyph` before `font` does not interfere with the success of the task, suggesting they are not mandatory prerequisites.  
- The submission succeeds when all required outputs (including `font_ready`) are present, regardless of the order of installation.  

**Unresolved Cases:**  
- **Prerequisite Uncertainty**: The evidence does not definitively rule out the possibility that `runtime` or `glyph` are prerequisites for `font`. Their installation may be coincidental or part of a broader dependency chain not observed in this case.  
- **Optimal Order**: While the trajectory shows a valid sequence, the rules allow reordering independent installations. No evidence confirms or denies whether a specific order improves efficiency or success rates.  

**Untested Possibilities:**  
- Installing `font` without prior `runtime` or `glyph` may still succeed, but this scenario is not tested here.  
- The impact of installing multiple components (e.g., `runtime`, `glyph`, `font`) in parallel versus sequentially remains unexplored.  

**Conclusion:**  
The trajectory supports the direct installation of `font` to achieve the required output. Other components may be installed independently, but their necessity or optimal order remains unresolved. This skill prioritizes direct action for the target output while acknowledging potential dependencies not confirmed by the evidence.
</trajectory_skill>

<trajectory_skill id="CU05-R04">


### Provisional Skill: Component Installation Sequence and Dependency Validation  
**Supported Rules:**  
1. **Sequential Installation:** Install components in an order that avoids voiding the image (e.g., install `glyph_ready`, `font_ready`, and `text_ready` before attempting other components).  
2. **Dependency Prerequisites:** Installing a component requires all its dependencies to be present. For example, `pdf_ready` may depend on components not installed in this trajectory (e.g., `layout_ready` or `export_ready`).  
3. **Single-Use Constraint:** Installing a component that is already ready or missing prerequisites voids the image, ending the order.  

**Applicability:**  
- Valid for workflows requiring `font_ready` as a target output.  
- Applicable when starting stock includes `runtime_ready` and no other components.  

**Unresolved Cases:**  
- The failure of `install_pdf` in this trajectory could stem from an untested possibility (e.g., `pdf_ready` depends on an unstated component like `layout_ready` or `export_ready`).  
- The evidence rules out installing `pdf_ready` without its prerequisites, but does not confirm which specific dependencies are required.  

**Alternative Explanations:**  
- The `pdf_ready` installation failure might be due to insufficient work units (reduced from 11 to 7 during the trajectory).  
- The `pdf_ready` component could have a hidden dependency (e.g., `raster_ready` or `preview_ready`) not addressed in this case.  

**Caveat:** This skill is derived from a single trajectory and cannot establish universal rules. Always verify dependencies before installation.
</trajectory_skill>

<trajectory_skill id="CU05-R05">


### Provisional Skill: Glyph Installation Dependency  
**Supported Rule**: Installing the `Runtime` component is a prerequisite for installing `Glyph`, as observed in this trajectory.  
**Applicability**: This rule applies when the target output is `glyph_ready` and no prior `runtime_ready` is available in `starting_stock`.  
**Observed Evidence**:  
- Step 1: `install_runtime` produced `runtime_ready`, which became available before `install_glyph` (step 3).  
- Step 3: `install_glyph` succeeded only after `runtime_ready` was present in `available_outputs`.  
- **Rules Out**: Installing `Glyph` without first installing `Runtime` (as seen in this case, attempting so would void the image).  

**Unresolved Cases**:  
- Alternative dependency chains (e.g., `Font` → `Glyph`) are not tested here.  
- No evidence confirms whether `Runtime` is universally required for `Glyph` or if this is an instance-specific constraint.  

**Action Guidance**:  
- Prioritize `install_runtime` before `install_glyph` when `glyph_ready` is the required output.  
- Verify `available_outputs` via `inspect` before installing `Glyph` to avoid irreversible failures.
</trajectory_skill>

<trajectory_skill id="CU05-R06">


### Provisional Skill: Glyph Installation Dependency  
**Supported Rule:** Installing the `glyph_ready` component is feasible when `runtime_ready` is already present in the starting stock. This is confirmed by the first step in the trajectory, where `install_glyph` succeeds without prerequisites, producing `glyph_ready` alongside the existing `runtime_ready`.  

**Observations:**  
- The trajectory begins with `runtime_ready` in starting_stock, and `install_glyph` completes successfully, establishing `glyph_ready` as a valid output.  
- Subsequent steps install unrelated components (`font_ready`, `text_ready`, etc.), which do not affect the initial success of `glyph_ready`.  
- The failure at `install_preview` (due to a missing prerequisite) is unrelated to the `glyph_ready` achievement and does not invalidate the earlier success.  

**Unresolved Cases:**  
- The failure of `install_preview` suggests potential dependencies untested in this instance (e.g., missing components like `layout_ready` or `screen_ready`). However, this does not rule out the validity of `glyph_ready` installation.  
- The task’s failure to complete (due to Preview’s prerequisite) does not negate the successful production of `glyph_ready`, which was the explicit target.  

**Alternative Explanations:**  
- The `install_preview` failure might stem from a prerequisite not listed in the starting_stock or a dependency chain not explored in this trajectory.  
- The presence of `runtime_ready` alone may not guarantee success for all components, but it is sufficient for `glyph_ready`.  

This skill applies specifically to scenarios where `glyph_ready` is the target and `runtime_ready` is pre-installed, but does not generalize to other components without further validation.
</trajectory_skill>

<trajectory_skill id="CU05-R07">


### Provisional Skill: Layout Installation Dependency Chain  
**Supported Rules:**  
1. **Prerequisite Installation Order**: To achieve `layout_ready`, install components in an order that ensures all prerequisites (e.g., `text_ready`, `font_ready`, `glyph_ready`, `runtime_ready`) are available before installing `layout`. This is inferred from the observed success of installing these components sequentially, followed by `layout`, without voiding the image.  
2. **Independent Reordering**: If components are independent (e.g., `export_ready` or `preview_ready`), they may be reordered without affecting the outcome. However, this remains untested in the provided trajectory.  
3. **Single-Use Constraint**: Installing a component already present in `available_outputs` or with missing prerequisites voids the image. The observed trajectory avoided this by installing only missing components.  

**Unresolved Cases:**  
- **Alternative Orders**: The trajectory does not test whether installing `layout` before `text` or `font` would fail. While the rules allow reordering independent installations, the evidence does not confirm whether such an order would succeed.  
- **Unlisted Dependencies**: The trajectory assumes `layout` depends on `text`, `font`, etc., but the rules do not explicitly define these dependencies. Other workflows might require different components.  

**Observations:**  
- The successful installation of `layout_ready` required prior installation of `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`.  
- The `submit_installation` step was valid because all required outputs (`layout_ready`) were available, and no prerequisites were missing.  

**Caveats:**  
- This example does not establish an "always" rule for the dependency chain. Other workflows might succeed with different orders if components are independent.  
- The absence of `export_ready` or `preview_ready` in the trajectory does not rule out their potential use in other scenarios.
</trajectory_skill>

<trajectory_skill id="CU05-R08">


### Skill: Layout Installation Dependency and Preview Prerequisite  
**Supported Rules:**  
1. **Install Layout After Core Components:** Layout (`layout_ready`) can be installed after installing `glyph`, `font`, and `text` components, as observed in the trajectory (steps 1–4). This sequence aligns with the required output `layout_ready` being achieved before the final step.  
2. **Preview Installation Prerequisite:** Installing `preview_ready` failed due to a missing processing prerequisite (step 6), indicating an untested dependency. The evidence rules out installing `preview` without fulfilling an unspecified prerequisite (e.g., `raster`, `pdf`, or another component).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains unidentified. While `raster_ready` was installed (step 5), the failure suggests an additional requirement not met in this instance.  
- Installing `preview` after `layout` may depend on context-specific conditions not captured in the trajectory.  

**Applicability:**  
- Use Rule 1 to prioritize core components (`glyph`, `font`, `text`, `layout`) for guaranteed progress toward `layout_ready`.  
- Avoid installing `preview` unless its prerequisite is confirmed, as the trajectory demonstrates a failure without clear cause.  

**Preserved Alternatives:**  
- The failure could stem from a missing component (e.g., `pdf_ready` or `print_ready`) or an order-dependent dependency (e.g., `layout` requiring `preview` in a different workflow).  
- The `raster_ready` installation (step 5) may or may not have contributed to the `preview` failure, as the trajectory does not clarify causal links.
</trajectory_skill>

<trajectory_skill id="CU05-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install `runtime_ready` first, followed by `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and finally `pdf_ready`. This sequence aligns with the observed trajectory where each step added a prerequisite for subsequent installations.  
2. **Prerequisite Enforcement**: Installing a component (e.g., `pdf_ready`) requires prior installation of dependent components (e.g., `layout_ready`, `text_ready`). Missing prerequisites void the image, as seen in the trajectory’s irreversible failure prevention.  
3. **Resource Management**: Each installation consumes one work unit, reducing remaining calls. The example used 6 work units (initial 11 → final 5), adhering to the "fewest calls" constraint.  

**Applicability**:  
- Valid for workflows requiring `pdf_ready` as the final output.  
- Assumes components are not independent (e.g., `pdf_ready` depends on `layout_ready` and `text_ready`).  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out other valid sequences if components are independent (e.g., `font_ready` could precede `glyph_ready`).  
- **Work Unit Limits**: If work units are exhausted before completing all steps, installation fails, but this was avoided in the example.  

**Observations**:  
- The trajectory’s success confirms the tested sequence, but no single example establishes an "always" rule.  
- The `submit_installation` step was valid only after all required outputs (`pdf_ready`) were ready, per the "submit when every requested output is ready" instruction.  

**Caveats**:  
- This skill is provisional; other sequences may work if dependencies are met.  
- The example’s success does not guarantee universal applicability due to potential variations in component dependencies.
</trajectory_skill>

<trajectory_skill id="CU05-R10">


### Provisional Skill: PDF Installation Prerequisites  
**Supported Rules:**  
- **Install PDF only after all required dependencies are met.**  
- **Missing prerequisites void the installation attempt.**  
- **Independent installations may be reordered, but dependencies must be resolved first.**  

**Observations:**  
- The trajectory shows `install_pdf` failed due to a `missing_processing_prerequisite` after installing `font_ready` and `glyph_ready`.  
- The starting stock included `runtime_ready`, but this was insufficient for PDF installation.  
- The failure indicates a dependency not satisfied by the installed components (`font`, `glyph`, `runtime`).  

**Unresolved Cases:**  
- **Untested possibility:** PDF may require additional components (e.g., `layout`, `text`, or `preview`) not installed in this case.  
- **Evidence rules out:** The presence of `font_ready`, `glyph_ready`, and `runtime_ready` alone was insufficient for PDF installation.  

**Alternative Explanations:**  
- The prerequisite could be a missing component (e.g., `layout_ready` or `text_ready`).  
- The order of installation might matter, even if dependencies are met.  
- The `runtime_ready` from starting stock might not fulfill the PDF-specific prerequisite.  

**Applicability:**  
This skill applies to cases where PDF installation fails due to unmet dependencies. It emphasizes verifying prerequisites before attempting installation, while preserving the possibility of other unresolved dependencies.
</trajectory_skill>

<trajectory_skill id="CU05-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules**:  
1. **Component Order Dependency**: Install components in the sequence `runtime → glyph → font → text → raster → screen → preview` to ensure all prerequisites are met before final submission. This order aligns with the observed trajectory where each step incrementally adds a required output without voiding the image.  
2. **Independent Reordering**: While the trajectory follows a specific sequence, the common instructions permit reordering independent installations. However, this example does not test alternative sequences, leaving their validity as untested possibilities.  
3. **Submission Condition**: Submit only when `preview_ready` is available, confirmed by the final step's successful publication acceptance.  

**Observations**:  
- The trajectory successfully installs all components sequentially, with each step increasing the `available_outputs` list without irreversible failure.  
- The final submission succeeds, validating the sequence as a valid path to achieving the target output.  

**Unresolved Cases**:  
- **Prerequisite Dependencies**: The context does not explicitly define dependencies between components (e.g., whether `runtime` is required for `glyph`). The observed success assumes no hidden dependencies, but this remains untested.  
- **Alternative Sequences**: The common instructions allow reordering, but this example does not explore other valid sequences, leaving their efficacy as unconfirmed possibilities.  

**Caveats**:  
- A single successful trajectory does not establish universal rules (e.g., this sequence may not work for all work orders).  
- The absence of failed attempts in the trajectory does not rule out potential conflicts in other contexts.  

This skill is provisional and should be validated against additional trajectories to confirm its generalizability.
</trajectory_skill>

<trajectory_skill id="CU05-R12">


### Skill: Dependency Verification for Preview Installation  
**Supported Rules:**  
- **Prerequisite Check:** Install Preview only after confirming all required components (e.g., Layout, Text, Font, or others) are present in `available_outputs`.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image and ends the order.  
- **Independent Reordering:** Legal installations can be reordered, but dependencies must be resolved before final steps.  

**Observations:**  
- The trajectory failed at `install_preview` due to a `missing_processing_prerequisite` error.  
- Before this step, `available_outputs` included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` but **not** `layout_ready` or other potential dependencies (e.g., `export_ready`, `raster_ready`).  
- The starting stock provided `runtime_ready`, but no explicit dependency list exists for `preview_ready`.  

**Unresolved Cases:**  
- **Untested Possibility:** Preview might require components not installed (e.g., `layout_ready`, `export_ready`, or `screen_ready`), but the evidence does not specify which.  
- **Alternative Explanation:** The failure could stem from an unlisted prerequisite or a misordered installation sequence.  

**Applicability:**  
This skill applies to workflows requiring `preview_ready` as a final output. It emphasizes verifying dependencies before installation, avoiding irreversible failures.  

**Caveat:** A single failure does not confirm or deny all potential prerequisites; further testing with varied component orders is required.
</trajectory_skill>

<trajectory_skill id="CU05-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness  
**Supported Rules**:  
1. **Dependency Chain**: To achieve `print_ready`, install components in the order: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `raster_ready` → `print_ready`. This sequence was validated in the trajectory, where each step added a prerequisite for the next.  
2. **Single-Use Installation**: Installing a component that is already present or missing prerequisites voids the image. The trajectory avoided this by ensuring each component was installed only once and in dependency order.  
3. **Resource Management**: Each installation consumes 1 work unit. The trajectory used 5 units (initial 11 → final 5), leaving 6 units for submission.  

**Observations**:  
- The trajectory successfully achieved `print_ready` by installing all preceding components.  
- No irreversible failures occurred, and submission was accepted.  

**Unresolved Cases**:  
- **Alternative Order**: The evidence does not rule out other installation sequences (e.g., skipping `raster_ready`). However, the trajectory’s success with this order supports it as a valid path.  
- **Implicit Dependencies**: The requirement to install `runtime_ready` first may stem from unspoken dependencies (e.g., system runtime for other components), but this is untested.  

**Caveats**:  
- This sequence is provisional; other valid orders may exist.  
- The trajectory does not test installing `print_ready` without prior components, so dependencies are inferred but not confirmed.
</trajectory_skill>

<trajectory_skill id="CU05-R14">


### Provisional Skill: Print Installation Dependency Chain  
**Supported Rules:**  
1. **Required Output Focus:** The task requires `print_ready`, so installations must prioritize components directly contributing to this output.  
2. **Prerequisite Validation:** Installations must confirm all prerequisites (e.g., `runtime_ready` from starting stock) are met before attempting to install a component.  
3. **Avoid Redundant/Unrelated Installations:** Installing non-essential components (e.g., `export_ready`) may void the candidate if dependencies for the target output (`print_ready`) are unmet.  

**Observations:**  
- The trajectory failed when attempting `install_export` (step 5), which was unrelated to the required `print_ready` output.  
- `runtime_ready` (from starting stock) and intermediate components (`glyph`, `font`, `text`, `raster`) were installed but did not address the core task.  
- The failure confirms that installing `export_ready` without resolving dependencies for `print_ready` invalidates the candidate.  

**Unresolved Cases:**  
- **Untested Possibility:** Installing `print_ready` directly might have succeeded if attempted earlier, but the trajectory did not include this step.  
- **Alternative Explanation:** The failure could stem from an unmet prerequisite for `print_ready` (e.g., missing components like `layout_ready` or `text_ready`), though `text_ready` was already installed.  

**Applicability:** This skill applies to tasks where the required output is explicitly defined (e.g., `print_ready`), and installations must align with that goal while validating dependencies.
</trajectory_skill>

<trajectory_skill id="CU05-R15">


### Provisional Skill: **Component Installation Order Flexibility**

**Supported Rules:**  
- Install components in any order, provided the required output (`raster_ready`) is eventually installed.  
- Reuse supplied and completed outputs to avoid redundant installations.  
- Submit only after all required outputs (including indirectly dependent components) are ready.  

**Applicability:**  
This rule applies when the required output depends on multiple components, and the installation sequence is not strictly dictated by dependencies. The trajectory demonstrates that installing non-essential components (e.g., `runtime`, `font`, `text`) before the target (`raster`) does not invalidate the workflow, as long as the final required output is achieved.  

**Unresolved Cases:**  
- **Dependency Hiding:** The evidence does not confirm whether components like `font` or `text` are prerequisites for `raster`. While the workflow succeeded, this could be coincidental or due to implicit dependencies.  
- **Optimal Efficiency:** Installing unnecessary components may waste work units (e.g., `work_units` decreased from 11 to 6 during the trajectory). A more efficient path might exist if dependencies were explicitly known.  

**Observations:**  
- The trajectory successfully installed `raster_ready` after sequentially installing other components, with no irreversible failures.  
- Submission was accepted, validating the workflow despite installing components not explicitly tied to the required output.  

**Alternative Explanations:**  
1. **Implicit Dependencies:** The required output (`raster_ready`) might depend on other components (e.g., `text`, `font`), making their installation necessary.  
2. **Redundant Installations:** The workflow could have achieved the goal by installing only `raster` directly, but the trajectory’s success does not rule out this possibility.  

This skill emphasizes flexibility in installation order but acknowledges the need for further validation of dependencies in future tasks.
</trajectory_skill>

<trajectory_skill id="CU05-R16">


### Skill: Sequential Component Installation for Raster Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install components in the sequence `glyph → font → text → layout → raster` to ensure prerequisites are met for each step. This order aligns with the observed success of installing `raster_ready` without voiding the image.  
2. **Prerequisite Validation**: Installing `preview` fails if dependencies (e.g., `layout` or `text`) are not explicitly confirmed. The failure in Step 6 rules out installing `preview` without additional prerequisites.  
3. **Resource Management**: Each installation consumes 1 work unit, reducing remaining calls. The trajectory demonstrates that installing five components (glyph, font, text, layout, raster) uses 5 units, leaving 6 units for potential retries or inspections.  

**Unresolved Cases**:  
- **Preview Dependency**: The failure to install `preview` (Step 6) suggests missing prerequisites, but the exact dependency chain (e.g., `layout` or `text`) is unclear.  
- **Task Scope**: The trajectory achieves `raster_ready` but does not confirm if `preview` or other components are required for the final deliverable.  

**Observations**:  
- `raster_ready` was successfully installed after `layout_ready`, confirming the sequence’s validity for the target output.  
- The failure in Step 6 does not invalidate prior steps, as the image was not voided until the final submission.  

**Alternative Explanations**:  
- The `preview` failure might stem from an unmet dependency (e.g., `pdf_ready` or `print_ready`), which were not installed in this trajectory.  
- The task’s success hinges solely on `raster_ready`, making the failure to install `preview` irrelevant to the primary objective.
</trajectory_skill>

<trajectory_skill id="CU05-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules:**  
- **Dependency Order:** To achieve `screen_ready`, install `runtime`, `glyph`, `font`, `text`, `raster`, and `screen` in sequence. Each step adds a component to `available_outputs`, ensuring prerequisites are met before installing `screen`.  
- **Single-Use Constraint:** Installing a component that is already ready voids the image. The trajectory avoids this by installing components only once.  
- **Submission Condition:** Submit only when `screen_ready` is present in `available_outputs` (confirmed in step 7).  

**Observations Establish:**  
- The trajectory successfully installs `screen_ready` after sequentially installing prior components, with no irreversible failures.  
- The order of installation aligns with the observed `available_outputs` progression, indicating dependencies between components.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., omitting `raster` or rearranging `font`/`text`) might still work, but the evidence here rules out such deviations.  
- The requirement for all listed components (except `screen`) to be installed before `screen` is inferred from the trajectory’s success, but not explicitly stated in rules.  

**Unresolved Cases:**  
- The exact dependency relationships between components (e.g., why `raster` precedes `screen`) remain unspecified.  
- The trajectory does not test parallel installations or skipped components, leaving alternative workflows unverified.  

**Applicability:** Valid for this instance but not generalized as an absolute rule.
</trajectory_skill>

<trajectory_skill id="CU05-R18">


### Provisional Skill: **Prerequisite Validation for Screen Installation**

**Supported Rules:**  
- **Dependency Check:** Installing the `screen_ready` component requires all its prerequisites to be installed and available in `available_outputs` before attempting installation.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image and ends the order, as observed in the failed `install_screen` step.  
- **Reordering Independence:** Independent installations (e.g., `font_ready`, `glyph_ready`, `runtime_ready`) can be performed in any order, but dependencies must be explicitly met.  

**Applicability:**  
This rule applies when the target output is `screen_ready` and the available outputs include components like `font_ready`, `glyph_ready`, or `runtime_ready`. It ensures that prerequisites (e.g., `layout_ready`, `text_ready`, or other unnamed dependencies) are verified before installation.  

**Unresolved Cases:**  
- **Missing Prerequisite Identification:** The failure in the trajectory does not specify which exact prerequisite was missing, leaving ambiguity about whether `layout_ready`, `text_ready`, or another component is required.  
- **Alternative Dependencies:** The evidence does not rule out the possibility that `screen_ready` depends on components not listed in the tools (e.g., external libraries or unmodeled dependencies).  

**Preserved Alternatives:**  
- The failure could stem from an unlisted dependency (e.g., `layout_ready` not installed).  
- The order of installation might matter if `screen_ready` requires a specific sequence of components (e.g., `runtime_ready` must be installed first).  

**Observation Summary:**  
The trajectory demonstrates that installing `screen_ready` without verifying all prerequisites results in a voided image. This establishes that prerequisite validation is critical but does not confirm the exact dependencies required for `screen_ready`.
</trajectory_skill>

<trajectory_skill id="CU05-R19">


### Provisional Skill: Text Component Installation for Required Output

**Supported Rules:**  
1. **Direct Installation Requirement:** The `install_text` tool is necessary to produce the required output `text_ready`. Observations confirm that `text_ready` becomes available only after explicitly installing the Text component.  
2. **Submission Validity:** Submission (`submit_installation`) is valid when all required outputs (e.g., `text_ready`) are present in `available_outputs`. The trajectory shows submission succeeded after `text_ready` was added.  
3. **Component Independence:** Other components (e.g., `runtime`, `font`, `glyph`) are installed independently and do not directly affect the required output. Their installation is unrelated to the task scope but may be part of a broader workflow.  

**Applicability:**  
This skill applies to work orders where the required output is a specific component (e.g., `text_ready`). It assumes that the required output is produced exclusively by its corresponding installation tool and that no dependencies exist between components for the task.  

**Unresolved Cases:**  
- **Alternative Dependencies:** The evidence does not rule out the possibility that other components (e.g., `layout`, `preview`) might indirectly influence `text_ready` in different contexts. However, this trajectory shows no such interdependencies.  
- **Work Unit Constraints:** The trajectory uses 4 work units (initial 11 → final 7). If work units were exhausted prematurely, installation might fail, but this case did not occur.  

**Caveats:**  
- A single successful trajectory does not confirm that `install_text` is always required for `text_ready` (e.g., if `text_ready` could be derived from other components in different scenarios).  
- The order of installation (e.g., `runtime`, `font`, `glyph` before `text`) may not be critical for this task but could affect other workflows.  

**Observed Steps:**  
- `install_text` was the final step before submission, confirming its necessity for the required output.  
- All installation steps were successful (`processing_completed`), and submission was accepted (`publication_accepted`).  

This skill is valid for tasks requiring direct component installation for a specific output, but alternative workflows or dependencies must be tested in other contexts.
</trajectory_skill>

<trajectory_skill id="CU05-R20">


### Skill: Text Installation Dependency  
**Supported Rules**:  
- **Prerequisite Order**: `install_font` and `install_glyph` must precede `install_text` to ensure `text_ready` is achievable.  
- **Independent Operations**: Components like `install_screen` are optional and unrelated to the `text_ready` target, but their installation may fail due to unmet prerequisites (e.g., missing dependencies not tied to the main task).  
- **Failure Isolation**: A failed installation (e.g., `install_screen`) does not invalidate prior successful steps (e.g., `text_ready`), as the work order terminates only if the final submission fails.  

**Observations**:  
- `text_ready` was successfully produced after `font_ready` and `glyph_ready` (steps 1–3).  
- `install_screen` failed due to a missing prerequisite, but this does not affect the validity of `text_ready`.  

**Unresolved Cases**:  
- The exact prerequisite for `install_screen` failure is unspecified, but it is unrelated to the `text_ready` workflow.  
- Whether `install_screen` is required for the task is untested, as the trajectory includes it as an unnecessary step.  

**Applicability**:  
This skill applies to workflows requiring `text_ready` where `font` and `glyph` components are prerequisites. Other components (e.g., `screen`, `preview`) may be optional and should be avoided unless explicitly needed.
</trajectory_skill>