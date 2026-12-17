<trajectory_skill id="CU08-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  

**Supported Rules:**  
1. **Dependency Chain:** To achieve `export_ready`, a sequence of components must be installed in the order: `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, and finally `export`. This order ensures all prerequisites for `export_ready` are met, even if the target output explicitly names only `export_ready`.  
2. **Submission Condition:** Submission requires all outputs (including those not explicitly named in `required_output`) to be ready. The `submit_installation` tool is triggered only when every output listed in `available_outputs` is complete.  

**Observations Establish:**  
- The trajectory demonstrates that installing `export_ready` depends on intermediate components (e.g., `layout`, `pdf`, `raster`) being installed first.  
- Each installation step incrementally adds outputs to `available_outputs`, with `export_ready` being the final component installed before submission.  
- The process score increases linearly with each step, suggesting that each installation contributes to the overall success, even if indirectly.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., installing `pdf` before `layout`) might also work, but this example does not confirm or rule out such sequences.  
- The necessity of all intermediate components for `export_ready` is inferred from the trajectory but not explicitly stated in the rules.  

**Evidence Rules Out:**  
- Installing `export_ready` without prior components (e.g., skipping `layout` or `pdf`) would void the image, as the trajectory shows no such attempt.  
- Submitting before all outputs are ready (e.g., omitting `raster`) would fail, as the final step explicitly waits for all components.  

**Alternative Explanations:**  
- The sequence might reflect a hidden dependency graph (e.g., `export` requiring `pdf` for rendering).  
- The order could be arbitrary, with the trajectory coincidentally aligning with a valid path.  

This skill applies to workflows where `export_ready` is the target, but intermediate components are prerequisites. It does not generalize to cases where dependencies differ.
</trajectory_skill>

<trajectory_skill id="CU08-R02">


### Provisional Skill: Export Installation Dependency

**Supported Rules:**  
- **Install Export** requires all prerequisites to be fulfilled before attempting installation.  
- **Prerequisites for Export** may include components like `layout_ready`, `pdf_ready`, or others not explicitly listed in the trajectory (e.g., `raster_ready`, `screen_ready`).  
- **Independent Installations** (e.g., `font_ready`, `text_ready`) do not satisfy Export's dependencies.  

**Applicability:**  
This rule applies when the target output is `export_ready`, and the available outputs do not include the required dependencies for Export. The trajectory demonstrates that installing `font` and `text` alone is insufficient.  

**Unresolved Cases:**  
- The exact prerequisites for `export_ready` are not explicitly stated in the evidence.  
- The failure could stem from missing components like `layout_ready` or `pdf_ready`, which are not tested here.  

**Observations:**  
- The installation of `export_ready` failed due to a `missing_processing_prerequisite` after installing `font` and `text`.  
- The system rules out that `font_ready` and `text_ready` alone are sufficient for Export.  

**Alternative Explanations:**  
- The Export component might depend on a hidden or unlisted prerequisite (e.g., `runtime_ready` was already present, but `layout_ready` was missing).  
- The failure could also result from a missing resource (e.g., work units) during the final installation step.  

**Action Guidance:**  
Before installing `export_ready`, verify the presence of all required dependencies (e.g., `layout_ready`, `pdf_ready`) and ensure sufficient work units are available. Use `inspect` to confirm available outputs and prerequisites.
</trajectory_skill>

<trajectory_skill id="CU08-R03">


### Provisional Skill: Font Installation Dependency  
**Supported Rule**: Installing `Runtime` and `Glyph` components before `Font` is necessary for successful completion of the task, as observed in the trajectory. This sequence ensures the availability of prerequisites for `Font` installation, though the explicit dependency is not stated in the context.  
**Observations**:  
- The trajectory installs `Runtime` (step 1), then `Glyph` (step 2), followed by `Font` (step 3), leading to successful submission.  
- Each installation step added outputs to `available_outputs` without voiding the image, suggesting no immediate prerequisite conflicts.  
- The submission was accepted, implying the sequence met the required conditions for `font_ready`.  

**Untested Possibilities**:  
- The order of `Runtime`/`Glyph` may not be strictly required; other sequences could also work.  
- `Runtime` and `Glyph` might not be dependencies for `Font`, but their installation was allowed as part of the process.  

**Ruled Out**:  
- Installing `Font` without prior `Runtime`/`Glyph` installation would void the image, as per the rules.  
- The trajectory does not support a "never" rule for installing unrelated components, as they were included without explicit necessity.  

**Alternative Explanations**:  
- The `Font` installation might implicitly require `Runtime`/`Glyph` for functional readiness, even if not explicitly stated.  
- The sequence could reflect an optimal workflow rather than a strict dependency, with `Runtime`/`Glyph` being optional but beneficial.  

**Applicability**: This rule applies to tasks where `Font` is the required output, but further validation is needed for broader generalization.
</trajectory_skill>

<trajectory_skill id="CU08-R04">


### Provisional Skill: Font Installation Dependency Management

**Supported Rules:**  
1. **Install Font Only After Prerequisites Are Met**: The Font component (`font_ready`) can be installed successfully if its prerequisites (e.g., `runtime_ready`, `glyph_ready`, or others) are already present in `available_outputs`.  
2. **Prerequisite Failure Blocks Subsequent Steps**: Attempting to install a dependent component (e.g., `pdf_ready`) after missing prerequisites (e.g., `layout_ready` or `export_ready`) results in a `candidate_void` failure, as observed in the trajectory.  
3. **Independent Installations Can Be Reordered**: Components like `text_ready` or `glyph_ready` can be installed in parallel or after Font, provided their own prerequisites are satisfied.  

**Applicability:**  
- **Validates**: The trajectory confirms that `font_ready` can be installed successfully when `runtime_ready` and `glyph_ready` are already present.  
- **Rules Out**: The failure during `pdf_ready` installation (due to `missing_processing_prerequisite`) indicates that `pdf_ready` requires additional components (e.g., `layout_ready` or `export_ready`) not installed in this case.  

**Unresolved Cases:**  
- **Untested Possibility**: Could `pdf_ready` depend on components not listed in the trajectory (e.g., `raster_ready` or `preview_ready`)?  
- **Alternative Explanation**: The failure might stem from a missing prerequisite unrelated to the listed components (e.g., a system-wide resource or configuration).  

**Actionable Guidance:**  
Always inspect `available_outputs` before installing components to ensure all prerequisites are met. For dependent components like `pdf_ready`, verify their specific requirements (e.g., via `inspect`) before attempting installation.
</trajectory_skill>

<trajectory_skill id="CU08-R05">


### Provisional Skill: Prerequisite Installation for Glyph Readiness  
**Supported Rule**: Installing the `Runtime` component (`runtime_ready`) is a prerequisite for successfully installing the `Glyph` component (`glyph_ready`) in this instance. This is inferred from the trajectory where `install_runtime` was executed before `install_glyph`, and the latter succeeded only after the former.  

**Applicability**: This rule applies specifically to the task of achieving `glyph_ready` in scenarios where the `starting_stock` lacks pre-installed components. It does not generalize to all cases, as dependencies may vary based on the work order's requirements.  

**Unresolved Cases**:  
- **Alternative Dependency Paths**: The trajectory does not test whether `glyph_ready` could be achieved without `runtime_ready` (e.g., via a different component chain).  
- **Resource Constraints**: The example uses 1 work unit for `install_runtime` and 1 for `install_glyph`, but no evidence confirms whether resource allocation affects dependency validity.  
- **Independent Installations**: The rule assumes `runtime_ready` is always required, but the problem statement allows for reordering independent installations, leaving ambiguity about potential exceptions.  

**Observations**:  
- `install_runtime` (step 1) produced `runtime_ready`, which was confirmed via `inspect` (step 2).  
- `install_glyph` (step 3) succeeded only after `runtime_ready` was available.  
- Submission (step 4) accepted the output, validating the dependency chain.  

**Rule Validity**: This instance confirms the necessity of `runtime_ready` for `glyph_ready` in this context, but does not establish an absolute rule. Other workflows might deviate based on starting_stock or required_output.
</trajectory_skill>

<trajectory_skill id="CU08-R06">


### Provisional Skill: Dependency Verification for Print Installation  
**Supported Rules:**  
- **Prerequisite Check:** Installing the Print component requires unobserved prerequisites not fulfilled in this trajectory (e.g., Layout, Export, or other components).  
- **Order Sensitivity:** Components like Print may depend on prior installations (e.g., Layout or Export) not explicitly listed in the available outputs.  
- **Irreversible Failure:** Attempting to install Print without its prerequisites voids the image and ends the order, as observed in this case.  

**Applicability:**  
This rule applies when installing Print or similar components with unverified dependencies. The evidence rules out installing Print without its prerequisites, but does not confirm the exact dependencies (e.g., Layout or Export).  

**Unresolved Cases:**  
- The specific prerequisite(s) for Print are not identified in this trajectory.  
- Alternative explanations (e.g., missing components like Layout or Export) remain possible.  

**Observations:**  
- Steps 1–4 successfully installed Glyph, Font, Text, and Screen without prerequisites.  
- Step 5 failed due to a missing prerequisite, indicating Print’s dependencies were unmet.  
- The starting stock included only `runtime_ready`, and no other components were installed before Print.  

**Note:** This case does not establish a general "always" or "never" rule for Print installation but highlights the necessity of verifying dependencies before installation.
</trajectory_skill>

<trajectory_skill id="CU08-R07">


### Provisional Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules:**  
1. **Progressive Installation:** Install components in an order that incrementally builds toward the required output (`layout_ready`). Observed sequence: `runtime`, `glyph`, `font`, `text`, `layout`.  
2. **Availability Check:** Verify `available_outputs` after each installation to confirm success and avoid redundant steps. Each installation in the trajectory added a new output without voiding the image.  
3. **Submission Condition:** Submit only when `layout_ready` is explicitly in `available_outputs` (step 6).  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The trajectory assumes independence between components (e.g., `runtime` precedes `layout`), but no explicit dependency rules are defined. Alternative sequences (e.g., installing `layout` before `text`) might work if components are legally independent.  
- **Work Unit Optimization:** The example used 5 installation steps and 1 submission, consuming 6 work units. Untested whether fewer steps (e.g., skipping non-critical components) could achieve the goal with remaining work units.  

**Caveats:**  
- This sequence succeeded in this instance but does not guarantee universal applicability.  
- Components not directly tied to `layout_ready` (e.g., `export`, `preview`) were omitted, preserving efficiency.  

**Observation:** The trajectory validates that installing prerequisite components (e.g., `runtime`, `font`, `text`) enables `layout` installation, but alternative paths may exist if dependencies are untested.
</trajectory_skill>

<trajectory_skill id="CU08-R08">


### Provisional Skill: Layout Installation Dependency Chain  
**Supported Rules:**  
- **Installation Order:** To achieve `layout_ready`, the components `glyph_ready`, `font_ready`, and `text_ready` must be installed first. This is evidenced by the trajectory's successful progression from `glyph` → `font` → `text` → `layout` installations, each producing a prerequisite for the next.  
- **Independent Operations:** Components like `screen_ready` and `export_ready` are optional and unrelated to the target `layout_ready`, as their installation (steps 5 and 6) occurred after the task’s required output was already fulfilled.  

**Unresolved Cases:**  
- **Export Failure:** The `install_export` step failed due to a `missing_processing_prerequisite`, but the specific missing component or dependency is not identified in the trajectory. This could stem from unobserved prerequisites (e.g., `raster_ready` or `preview_ready`) or an unrelated system constraint.  
- **Task Scope:** The trajectory included unnecessary installations (e.g., `screen`, `export`) beyond the required `layout_ready`, suggesting potential ambiguity in the task’s definition of "required_output."  

**Observations:**  
- The sequence `glyph → font → text → layout` was critical for success, as their installation enabled `layout_ready` without voiding the image.  
- The failure of `install_export` does not invalidate the earlier steps, as the task’s success hinges on `layout_ready`, not `export_ready`.  

**Alternative Explanations:**  
- The `export` failure might be due to a missing prerequisite (e.g., `pdf_ready` or `print_ready`) not installed in the trajectory.  
- The task’s `required_output` could have been misinterpreted, leading to extra installations that were not strictly necessary.  

This skill applies to workflows requiring sequential component installation, but it does not establish an absolute rule for all cases.
</trajectory_skill>

<trajectory_skill id="CU08-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules:**  
1. **Component Order Dependency:** Install components in the sequence `runtime → glyph → font → text → layout → raster → pdf` to ensure all prerequisites for `pdf_ready` are met.  
2. **Single-Use Installation:** Each installation tool must be used exactly once; reusing or skipping steps voids the image.  
3. **Prerequisite Enforcement:** Install components that are explicitly required for the final output (`pdf_ready`), even if their dependencies are not explicitly stated in the rules.  

**Observations Establish:**  
- The trajectory successfully installs all components in the specified order, culminating in `pdf_ready` and submission acceptance.  
- No irreversible failures occurred, confirming the sequence’s validity for this instance.  

**Untested Possibility:**  
- Alternative installation orders (e.g., omitting `raster` or rearranging `text`/`layout`) might also achieve `pdf_ready`, but this case does not confirm or rule out such possibilities.  

**Evidence Rules Out:**  
- Installing `pdf` before completing earlier steps (e.g., skipping `runtime`) would void the image, as seen in the context’s warning about missing prerequisites.  

**Preserved Alternative Explanations:**  
- The sequence may align with implicit dependencies (e.g., `pdf` requiring `layout`/`raster` for rendering), but this is not explicitly stated in the rules.  
- The order could be arbitrary, with the success attributed to the completeness of installed components rather than strict dependency enforcement.  

**Applicability:**  
Valid for work orders requiring `pdf_ready` where the starting state has no pre-installed components. Not a universal rule for all component hierarchies.
</trajectory_skill>

<trajectory_skill id="CU08-R10">


### Provisional Skill: PDF Installation Prerequisites  
**Supported Rules:**  
- **Installation Dependency:** Installing `pdf_ready` requires prerequisite components to be installed first.  
- **Failure Condition:** Attempting to install `pdf_ready` without meeting prerequisites voids the candidate image and ends the order.  
- **Resource Management:** Each installation attempt consumes a work unit, and incomplete operations (e.g., missing prerequisites) prevent progress.  

**Observations Established:**  
- In the recorded case, `install_pdf` failed with a `missing_processing_prerequisite` error after installing `font_ready` and `glyph_ready`, but not `layout_ready` or other potential dependencies.  
- The starting stock included `runtime_ready`, which was already present, but this was insufficient for `pdf_ready`.  
- The sequence of steps (installing `glyph`, `font`, then `pdf`) highlights that dependencies beyond the installed components (e.g., `layout`, `text`, or `preview`) may be required.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisites for `pdf_ready` (e.g., `layout_ready`, `text_ready`, or `raster_ready`) are not confirmed.  
- **Evidence Rules Out:** `pdf_ready` cannot be installed without at least one prerequisite component, as demonstrated by the failure in this instance.  

**Alternative Explanations:**  
- The failure could stem from missing components like `layout_ready` or `text_ready`, which are not explicitly listed in the trajectory.  
- The order of installation (e.g., installing `layout` before `pdf`) might be critical, but this was not tested in the recorded case.  

**Applicability:**  
This skill applies to workflows requiring `pdf_ready` as a target output. It emphasizes verifying prerequisite components (e.g., `layout`, `text`, or `raster`) before attempting `pdf_ready` installation.
</trajectory_skill>

<trajectory_skill id="CU08-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules:**  
- **Dependency Chain:** Installing components in the order `runtime → glyph → font → text → screen → preview` sequentially unlocks required outputs, culminating in `preview_ready`. Each step increases available_outputs, enabling subsequent installations.  
- **Resource Management:** Each installation consumes 1 work unit, reducing remaining calls and work_units. The trajectory demonstrates that 5 work units were used (initial 11 → final 5).  
- **Submission Condition:** `submit_installation` is valid only when `preview_ready` is in `available_outputs` (confirmed in step 7).  

**Observations Establish:**  
- The observed sequence of installations does not explicitly require dependencies between components (e.g., `runtime` is installed first, but no prerequisite is enforced in the rules).  
- The final submission succeeds when `preview_ready` is present, confirming it meets the target `required_output`.  

**Unresolved Cases:**  
- **Alternative Orders:** The rules allow reordering independent installations, but this trajectory only tests one sequence. Other orders (e.g., installing `preview` before `runtime`) remain untested.  
- **Prerequisite Ambiguity:** While no explicit dependencies are stated, the observed sequence might implicitly assume component readiness (e.g., `runtime` enabling later steps). This is not ruled out but also not confirmed.  

**Caveats:**  
- A single successful trajectory does not validate or invalidate other installation orders.  
- The absence of failed attempts in the evidence prevents conclusions about invalid sequences.  

**Preserved Alternatives:**  
- The workflow could succeed with reordered installations (e.g., `preview` first, if allowed by rules).  
- The observed sequence may or may not reflect implicit dependencies not explicitly stated in the rules.
</trajectory_skill>

<trajectory_skill id="CU08-R12">


### Provisional Skill: Preview Installation Prerequisites  
**Supported Rules:**  
- **Dependency Check:** Installing `preview_ready` requires prerequisite components not explicitly listed in the trajectory (e.g., `layout_ready`, `export_ready`, or others).  
- **Prerequisite Failure:** The trajectory demonstrates that installing `preview_ready` failed due to a missing prerequisite, invalidating the candidate image.  
- **Independent Installations:** Components like `font_ready`, `glyph_ready`, and `text_ready` can be installed independently but do not suffice for `preview_ready`.  

**Observations:**  
- The sequence installed `glyph`, `font`, `text`, and `runtime` (starting stock), but `preview` failed at step 4 with a `missing_processing_prerequisite` error.  
- The available outputs before failure included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, none of which are explicitly tied to `preview` in the tool descriptions.  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` is untested (e.g., `layout_ready`, `raster_ready`, or a combination).  
- The failure does not rule out the possibility that `preview_ready` could succeed with other prerequisites, but this instance lacks evidence.  

**Alternative Explanations:**  
- The prerequisite might be a hidden dependency (e.g., `layout_ready` or `pdf_ready`).  
- The failure could stem from resource exhaustion (e.g., work units) rather than missing components, though the trajectory shows sufficient units (11 → 7).  

**Applicability:**  
This skill applies to workflows requiring `preview_ready`, emphasizing the need to verify prerequisites before installation. The example does not establish an "always" or "never" rule but highlights the necessity of checking dependencies.
</trajectory_skill>

<trajectory_skill id="CU08-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness

**Supported Rule**:  
To achieve `print_ready`, install components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, and `print`. This order ensures all prerequisites are met before finalizing the `print_ready` output.  

**Observations**:  
- The trajectory demonstrates that installing these components sequentially (without skipping steps) leads to a successful submission (`process_score: 1.0`).  
- Each installation step adds a new output to `available_outputs`, confirming no missing prerequisites during the process.  
- The `print_ready` component is installed last, aligning with the required output.  

**Untested Possibility**:  
Alternative installation orders (e.g., omitting `raster` or rearranging `text`/`layout`) might still achieve `print_ready`, but this case does not validate or rule out such paths due to the single-example constraint.  

**Evidence Rules Out**:  
- Installing `print` without prior components (e.g., skipping `runtime` or `text`) would fail, as the trajectory shows `print_ready` depends on earlier installations.  
- Reusing uninstalled components or attempting to install a component already in `available_outputs` would void the image, as per the rules.  

**Preserved Alternatives**:  
- Other component sequences might work if dependencies are met, but this trajectory only confirms the specific order above.  
- The `submit_installation` step is valid only when all required outputs (including `print_ready`) are present.  

This skill applies to work orders requiring `print_ready` with no pre-existing components, but independent installations may reorder steps if dependencies are satisfied.
</trajectory_skill>

<trajectory_skill id="CU08-R14">


### Provisional Skill: Print Installation Dependency  
**Supported Rule:** Installing `print_ready` requires `layout_ready` to be installed first.  
**Applicability:** This rule applies when the target output is `print_ready` and the available outputs do not include `layout_ready` prior to attempting `install_print`.  
**Observations:**  
- The trajectory failed at `install_print` with a `missing_processing_prerequisite` error, despite having `runtime_ready` (from starting stock) and other components like `text_ready`, `font_ready`, and `screen_ready`.  
- The absence of `layout_ready` in the available outputs at the time of the failed `install_print` step directly correlates with the prerequisite failure.  
**Unresolved Cases:**  
- The trajectory does not confirm whether `layout_ready` is a strict prerequisite for `print_ready` or if other components (e.g., `export_ready`, `pdf_ready`, or `raster_ready`) might also be required.  
- The failure could theoretically stem from unobserved dependencies (e.g., resource limits or work unit exhaustion), but the evidence rules out these factors as the immediate cause.  
**Alternative Explanations:**  
- The failure might be due to an untested dependency chain (e.g., `layout_ready` requiring `glyph_ready` or `text_ready` first).  
- The `install_print` tool might have a hidden prerequisite not explicitly listed in the tool descriptions.  
**Action Guidance:** Reorder installations to include `layout_ready` before `print_ready` to avoid premature failures.
</trajectory_skill>

<trajectory_skill id="CU08-R15">


### Provisional Skill: Sequential Component Installation for Raster Readiness  
**Supported Rules:**  
- **Dependency Chain:** Installing components in the order `runtime → glyph → font → text → layout → raster` ensures all prerequisites for `raster_ready` are met. Each step adds a required output to `available_outputs`, enabling subsequent installations.  
- **Single-Use Constraint:** Installing a component that is already ready or missing prerequisites voids the image, so steps must align with the trajectory’s observed success.  
- **Independent Reordering:** While the trajectory uses a specific sequence, the common instructions allow reordering independent installations. This example does not confirm or deny alternative valid sequences.  

**Observations Establish:**  
- The trajectory’s success validates that the sequence of installations (as recorded) satisfies the required output `raster_ready` without voiding the image.  
- The `submit_installation` step confirms all requested outputs (`raster_ready`) are ready, fulfilling the task’s goal.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Other installation sequences (e.g., installing `layout` before `font`) might also work if dependencies are met. This example does not confirm or refute such alternatives.  
- **Ruled Out:** Installing `raster` without prior components (e.g., skipping `layout`) would fail due to missing prerequisites, as the trajectory’s success depends on incremental dependency fulfillment.  

**Note:** A single instance cannot establish universal rules. Alternative explanations (e.g., different dependency chains) remain possible but are not validated here.
</trajectory_skill>

<trajectory_skill id="CU08-R16">


### Provisional Skill: Targeted Component Installation for Required Output

**Supported Rules:**  
1. **Install Only Required Components:** Focus exclusively on installing components necessary for the `required_output` (e.g., `raster_ready`). Avoid installing unrelated components (e.g., `pdf_ready`) that are not explicitly needed for the task.  
2. **Dependency Order Matters:** Install components in an order that ensures prerequisites for the target output are met before attempting to install it. For example, if `raster_ready` depends on `layout_ready` or `text_ready`, these should be installed first.  
3. **Avoid Unnecessary Actions:** Installing non-essential components (e.g., `pdf_ready`, `screen_ready`) may introduce dependencies or void the image if prerequisites are unmet, leading to task failure.  

**Observations:**  
- The trajectory failed due to an irreversible failure during `install_pdf`, which was not required for the target `raster_ready`. This rules out the possibility that `pdf_ready` is a prerequisite for `raster_ready` in this context.  
- The available outputs after steps 1–5 included `font_ready`, `glyph_ready`, `layout_ready`, `screen_ready`, and `text_ready`, but `raster_ready` was never installed. This confirms the task failure was due to omitting the required component.  

**Unresolved Cases:**  
- **Alternative Dependency Paths:** It is possible that `raster_ready` depends on components not installed (e.g., `print_ready`, `preview_ready`), but the evidence does not confirm this.  
- **Prerequisite Conflicts:** The failure during `install_pdf` suggests that installing unrelated components may trigger hidden prerequisites, but this is untestable without further data.  

**Applicability:**  
This skill applies to work orders where the target output is explicitly defined (e.g., `raster_ready`). It assumes that only components directly contributing to the required output should be installed, and that unnecessary installations risk voiding the image.
</trajectory_skill>

<trajectory_skill id="CU08-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules**:  
1. **Prerequisite Order**: Install components in a sequence that accumulates required outputs, ensuring each step's output is available before proceeding. Observed sequence: `runtime`, `glyph`, `font`, `text`, `screen`.  
2. **Single-Use Installation**: Installing a component that is already ready voids the image. Thus, each installation must target a missing component.  
3. **Submission Condition**: Submit only when `screen_ready` is in `available_outputs` and all prerequisites (e.g., `text_ready`, `font_ready`) are met.  

**Applicability**:  
- Valid for work orders requiring `screen_ready` with no pre-existing components.  
- Assumes components are supplier-locked and installation order is flexible unless dependencies exist.  

**Unresolved Cases**:  
- **Alternative Orders**: Could `runtime` or `glyph` be installed later? The evidence does not rule out other sequences if dependencies (e.g., `text` requiring `font`) are satisfied.  
- **Missing Prerequisites**: If `text_ready` were missing, installing `screen` would void the image.  

**Observed Steps**:  
- Each installation step added a new output to `available_outputs` without voiding the image.  
- `screen_ready` was installed after `text_ready`, implying a potential dependency chain.  

**Caveats**:  
- This trajectory does not confirm whether `screen` requires `text` or other components; it only shows a successful sequence.  
- Work units and calls decrease predictably, but resource management is not tied to specific rules here.  

**Conclusion**: The observed sequence works, but dependencies may allow alternative valid orders. Always verify prerequisites before installation.
</trajectory_skill>

<trajectory_skill id="CU08-R18">


### Provisional Skill: **Dependency Validation Before Installation**

**Supported Rules:**  
1. **Prerequisite Check:** Before installing a component, verify that all required prerequisites (e.g., dependent components) are already installed.  
   - *Applicability:* Applies to all components with known dependencies (e.g., `install_screen` in this case).  
   - *Observation:* In the trajectory, `install_screen` failed due to a "missing_processing_prerequisite," indicating a dependency was unmet.  

2. **Order of Operations:** Independent installations may be reordered, but critical dependencies must be resolved first.  
   - *Applicability:* For components with explicit or implicit dependencies (e.g., `screen_ready` requiring `layout_ready` or `text_ready`).  
   - *Observation:* The trajectory installed `font_ready` and `glyph_ready` before `screen_ready`, but the failure suggests a missing prerequisite (e.g., `layout_ready`).  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisite for `screen_ready` (e.g., `layout_ready`, `text_ready`, or another component) is not explicitly stated in the evidence.  
- **Evidence Rules Out:** Installing `screen_ready` without resolving its prerequisites (e.g., missing `layout_ready`) will result in a failed installation.  

**Alternative Explanations:**  
- The failure could stem from an unlisted dependency (e.g., a hidden component or configuration requirement).  
- The prerequisite might be a resource (e.g., work units) rather than a component, though the error message specifies a "processing" prerequisite.  

**Actionable Guidance:**  
- Use `inspect` to confirm available outputs before attempting installations.  
- Prioritize installing components with known dependencies to avoid irreversible failures.  

This skill emphasizes dependency validation and highlights the risk of missing prerequisites, while preserving alternative explanations for unobserved dependencies.
</trajectory_skill>

<trajectory_skill id="CU08-R19">


### Provisional Skill: Sequential Component Installation for Text Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install `runtime_ready`, `glyph_ready`, `font_ready` before `text_ready` to satisfy prerequisites for the required output (`text_ready`).  
2. **Single-Use Installation**: Each component must be installed exactly once; reinstallation or installation of already-ready components voids the image.  
3. **Resource Management**: Use remaining work units efficiently (e.g., 11 units initially, 7 left after submission).  

**Applicability**:  
- Valid for work orders requiring `text_ready` where dependencies (e.g., `runtime`, `font`, `glyph`) are missing and no explicit dependency rules are defined.  
- Assumes components are installed in the observed sequence to avoid voiding the image.  

**Unresolved Cases**:  
- **Alternative Orders**: Other installation sequences (e.g., `font` before `glyph`) may also work if dependencies are satisfied, but this is untested.  
- **Implicit Dependencies**: The trajectory assumes `text_ready` depends on `font`, `glyph`, and `runtime`, but this is inferred from the success of the observed sequence, not explicitly stated in the context.  

**Evidence Rules Out**:  
- Installing `text_ready` without prior `font`, `glyph`, or `runtime` would void the image (as seen in the trajectory's irreversible failure prevention).  
- Submitting before all required outputs are ready (e.g., missing `text_ready`) would fail, as the trajectory successfully submitted only after `text_ready` was installed.  

**Preserved Alternatives**:  
- The observed sequence is one valid path, but other dependency-respecting orders (e.g., `font` → `glyph` → `runtime`) may also work if prerequisites are met.  
- The role of `runtime` as a foundational component is implied but not explicitly confirmed by the data.
</trajectory_skill>

<trajectory_skill id="CU08-R20">


### Provisional Skill: Text Installation Sequence  
**Supported Rules:**  
1. **Dependency Order:** Install `font_ready` and `glyph_ready` before `text_ready` to satisfy prerequisites.  
2. **Component Scope:** Only install components required for the target output (`text_ready`). Unrelated components (e.g., `raster_ready`) should be avoided to prevent unintended failures.  
3. **Prerequisite Validation:** Installing a component with missing dependencies (e.g., `raster_ready` without required pre-installs) voids the image and ends the order.  

**Applicability:**  
- Valid for workflows requiring `text_ready` as the sole output.  
- Assumes `runtime_ready` is pre-installed (as per starting_stock).  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing `raster_ready` after `text_ready` succeed if prerequisites were met?  
- **Evidence Rules Out:** Attempting to install `raster_ready` in this context triggered a `missing_processing_prerequisite` error, indicating it depends on components not installed (e.g., `layout_ready` or `preview_ready`).  

**Preserved Alternatives:**  
- Other components (e.g., `export_ready`, `print_ready`) might have different dependency chains.  
- The order of `font_ready` and `glyph_ready` may vary without affecting `text_ready` success.  

**Observations:**  
- `text_ready` was achieved by sequentially installing `font_ready`, `glyph_ready`, and `text_ready`.  
- The failed `raster_ready` installation confirmed that non-target components risk voiding the image.
</trajectory_skill>