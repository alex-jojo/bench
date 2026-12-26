<trajectory_skill id="CU03-R01">


### Skill: Sequential Component Installation for Export Readiness  
**Rules:**  
1. **Dependency Chain:** To achieve `export_ready`, install components in the order: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`. This sequence ensures all prerequisites for `export_ready` are met, even if dependencies are not explicitly listed.  
2. **Minimal Installation:** Only install components required for the final output (`export_ready`). Other components (e.g., `runtime`, `glyph`) are not inherently necessary but were installed in this case due to implicit dependencies or process constraints.  
3. **Submission Trigger:** Submit only after `export_ready` is produced, as confirmed by the terminal observation of `publication_accepted`.  

**Observations:**  
- The trajectory shows `export_ready` was achieved after installing six preceding components, with each step incrementally adding outputs to `available_outputs`.  
- The final submission succeeded, validating the sequence as a valid path to completion.  

**Unresolved Cases:**  
- The evidence does not confirm whether the six preceding components are strictly required for `export_ready` or if their installation was coincidental.  
- Alternative explanations (e.g., independent installations, resource constraints) are possible but not tested in this instance.  

**Applicability:**  
This skill applies to work orders requiring `export_ready` where dependencies are inferred from the installation order. It does not generalize to all scenarios, as other workflows might achieve `export_ready` with fewer steps.
</trajectory_skill>

<trajectory_skill id="CU03-R02">


### Provisional Skill: Export Installation Prerequisites  
**Supported Rules:**  
- Installing the `export_ready` component requires unobserved prerequisites not fulfilled in this instance.  
- The failure of `install_export` (step 4) confirms that missing prerequisites invalidate the installation, as evidenced by the `missing_processing_prerequisite` error.  
- The sequence of installing `glyph_ready` and `font_ready` (steps 1–3) did not satisfy the dependency chain for `export_ready`, despite runtime_ready being pre-supplied.  

**Applicability:**  
This rule applies to cases where `export_ready` is required, but the trajectory includes incomplete dependencies. The evidence rules out the possibility of installing `export_ready` without fulfilling its prerequisites, but does not specify which components are required.  

**Unresolved Cases:**  
- The exact prerequisite(s) for `export_ready` remain unidentified.  
- Alternative explanations include dependencies on components like `layout_ready`, `text_ready`, or unlisted prerequisites.  
- The order of installation (e.g., requiring `layout` before `export`) may influence success, but this is untested here.  

**Observations:**  
- `install_export` failed due to a prerequisite gap, not resource exhaustion or invalid actions.  
- `glyph_ready` and `font_ready` were installed but insufficient for `export_ready`.  
- The starting stock included `runtime_ready`, which was not the missing prerequisite.  

This skill emphasizes that `export_ready` installation is conditional on unobserved dependencies, and its failure here does not preclude success in other contexts with proper prerequisites.
</trajectory_skill>

<trajectory_skill id="CU03-R03">


### Provisional Skill: Font Installation Dependency Chain  
**Supported Rule**: To achieve `font_ready`, the installation of `runtime_ready` and `glyph_ready` must precede `font_ready`.  
**Applicability**: This rule applies when the required output is `font_ready` and the starting state has no pre-installed components.  
**Observations**:  
- The trajectory successfully installs `runtime_ready` (Step 1), `glyph_ready` (Step 2), and `font_ready` (Step 3) in sequence, followed by submission.  
- Each installation step adds a new output to `available_outputs`, confirming dependencies are met.  
- The system accepts the submission only after all three components are installed, validating the dependency chain.  

**Unresolved Cases**:  
- **Alternative Explanation**: Could `font_ready` be installed independently without `runtime` or `glyph`? The evidence rules this out, as the trajectory fails if any prerequisite is omitted (e.g., skipping `runtime` would void the image).  
- **Untested Possibility**: Could the order of `runtime`/`glyph` installation be reversed? The trajectory’s success does not confirm or deny this; the rule only specifies the necessity of both, not their order.  

**Key Constraint**: Independent installations may be reordered, but `runtime` and `glyph` must be installed before `font`. This ensures all prerequisites are met for the final output.
</trajectory_skill>

<trajectory_skill id="CU03-R04">


### Provisional Skill: Font Installation Dependency  
**Supported Rule:** Installing the `font_ready` component requires the prior installation of `runtime_ready` and does not depend on other components like `text_ready` or `glyph_ready`.  
**Applicability:** This rule applies when the starting stock includes `runtime_ready` and no other components, as observed in the trajectory. The successful installation of `font_ready` after `runtime_ready` confirms this dependency.  

**Observations:**  
- The trajectory demonstrates that `install_font` completes successfully (producing `font_ready`) when `runtime_ready` is already present.  
- The failure of `install_pdf` in step 4 (due to a missing prerequisite) does not affect the validity of the `font_ready` installation, as `pdf_ready` was not a required output.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `font_ready` require additional components beyond `runtime_ready` in other scenarios?  
- **Evidence Rules Out:** The successful installation of `font_ready` without `text_ready` or `glyph_ready` confirms these are not prerequisites for this specific task.  

**Alternative Explanations:**  
- The `pdf_ready` failure might stem from a separate dependency (e.g., `layout_ready` or `export_ready`), but this does not invalidate the `font_ready` installation.  
- The task’s success hinges solely on achieving `font_ready`, which was met, even if other components (like `pdf_ready`) failed.  

**Conclusion:** The trajectory establishes that `font_ready` can be reliably installed when `runtime_ready` is present, but other components (e.g., `pdf_ready`) may have independent prerequisites not addressed in this case.
</trajectory_skill>

<trajectory_skill id="CU03-R05">


### Provisional Skill: Direct Installation of Required Component

**Supported Rules:**  
1. **Install the required component directly** (e.g., `install_glyph`) if its prerequisites are met or irrelevant to the task.  
2. **Use `inspect` to confirm** that the required output (e.g., `glyph_ready`) is available before submission.  
3. **Submit immediately** once the required output is ready, regardless of other installed components (e.g., `runtime_ready`).  

**Applicability:**  
This skill applies when the required output (e.g., `glyph_ready`) is explicitly listed in the work order, and no dependencies are explicitly stated. It assumes that installing the required component directly is sufficient to meet the task goal, even if other components (e.g., `runtime`) are installed as part of the process.  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing additional components (e.g., `runtime`) inadvertently create conflicts or dependencies that invalidate the required output?  
- **Evidence Rules Out:** The trajectory shows that installing `runtime` first did not prevent the successful installation of `glyph_ready`, indicating no direct dependency between them in this context.  

**Preserved Alternatives:**  
- Other components (e.g., `font`, `layout`, `pdf`) may still have hidden dependencies not observed here.  
- The order of installation for unrelated components (e.g., `runtime` vs. `glyph`) may vary without affecting the outcome.  

**Observations:**  
- The trajectory successfully achieved the goal by installing `glyph` directly after `runtime`, then submitting.  
- `inspect` confirmed availability of `glyph_ready` before submission.  
- No irreversible failures occurred, and the task was accepted.  

This skill prioritizes efficiency by avoiding unnecessary steps (e.g., installing `runtime` if not required) while ensuring the required output is met.
</trajectory_skill>

<trajectory_skill id="CU03-R06">


### Skill: Glyph Installation with Runtime Dependency  
**Supported Rules:**  
- **Install Glyph** can be performed if `runtime_ready` is present (confirmed by initial stock).  
- **Preview installation** fails if prerequisites (e.g., `layout_ready` or `print_ready`) are missing (observed in step 5).  
- **Independent installations** (e.g., `font_ready`, `text_ready`) can proceed without affecting Glyph readiness.  

**Applicability:**  
- Use `install_glyph` first when `runtime_ready` is available to ensure Glyph readiness.  
- Avoid installing `preview_ready` or `print_ready` without verifying dependencies (e.g., `layout_ready`).  

**Unresolved Cases:**  
- The failure of `install_preview` does not confirm or deny the necessity of `layout_ready` or other components; it only indicates a missing prerequisite.  
- Alternative dependencies for `preview_ready` (e.g., `raster_ready`) remain untested in this context.  

**Observations:**  
- `glyph_ready` was successfully installed (step 1) with `runtime_ready` present.  
- `install_preview` failed (step 5) due to a voided candidate, ruling out its execution without prerequisites.  
- No evidence confirms or denies dependencies for `preview_ready` beyond the observed failure.
</trajectory_skill>

<trajectory_skill id="CU03-R07">


### Provisional Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install `runtime_ready` first, followed by `glyph_ready`, `font_ready`, `text_ready`, and finally `layout_ready`. This sequence aligns with the observed trajectory where each step added a prerequisite for subsequent installations.  
2. **Prerequisite Validation**: Install only missing components; avoid redundant installations (e.g., skipping `runtime_ready` would void the image).  
3. **Submission Condition**: Submit only when `layout_ready` is among available outputs, confirmed by the terminal observation of `publication_accepted`.  

**Applicability**:  
- Valid for work orders requiring `layout_ready` as the sole target output.  
- Assumes no prior components in `starting_stock` (as in this case).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out independent reordering (e.g., installing `font_ready` before `glyph_ready`).  
- **Prerequisite Ambiguity**: The trajectory does not explicitly confirm dependency chains (e.g., whether `text_ready` is strictly required for `layout_ready`).  

**Observations**:  
- Each installation step incrementally expanded `available_outputs`, culminating in `layout_ready`.  
- No irreversible failures occurred, and the final submission was accepted.  

**Untested Possibility**:  
- A different sequence (e.g., `install_font` before `install_glyph`) might still succeed if components are independent.  
- A single example (this trajectory) cannot confirm or deny such alternatives.  

**Evidence Rules Out**:  
- Installing `layout_ready` before `text_ready` or other components would void the image (as seen in the irreversible failure rule).  
- Skipping any step in the observed sequence would leave prerequisites unmet, preventing submission.  

**Preserved Alternatives**:  
- Other component orders may work if dependencies are met.  
- Work unit constraints or resource availability could alter the optimal sequence.
</trajectory_skill>

<trajectory_skill id="CU03-R08">


### Skill: Layout Installation Dependency  
**Supported Rules**:  
- Install `layout_ready` **only after** `font_ready`, `glyph_ready`, and `text_ready` are installed (observed in steps 2–4).  
- `layout_ready` does not require `runtime_ready` (already present in starting stock, but not explicitly tied to layout installation).  
- Installing `layout_ready` consumes 1 work unit and reduces remaining calls by 1.  

**Applicability**:  
This rule applies when the target is `layout_ready` and the starting stock includes `runtime_ready`. Independent installations (e.g., `raster_ready`, `preview_ready`) may interfere with task success if they trigger irreversible failures (e.g., step 6’s `preview` failure voids the candidate).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `layout_ready` be installed without `text_ready`? The evidence does not confirm or deny this (steps 2–4 install `text` before `layout`).  
- **Evidence Rules Out**: Installing `layout_ready` after missing `font_ready` or `glyph_ready` would fail (steps 2–4 show dependencies).  

**Preserved Alternatives**:  
- The task failure in step 6 (preview) does not invalidate `layout_ready` installation, but it terminates the order.  
- `layout_ready` may be achievable independently, but subsequent steps could override the outcome.  

**Observations**:  
- After step 4, `layout_ready` is confirmed in `available_outputs` (process_score 0.8).  
- The failure in step 6 is unrelated to `layout_ready` but invalidates the entire order.  

**Conclusion**:  
Install `layout_ready` sequentially after `font`, `glyph`, and `text` components. Avoid installing unrelated components (e.g., `preview`) that may trigger irreversible failures.
</trajectory_skill>

<trajectory_skill id="CU03-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  

**Supported Rules:**  
1. **Component Dependencies:** Install components in an order that progressively builds prerequisites, ensuring each step adds a new output to `available_outputs`. For example, `runtime_ready` (step 1) may act as a foundational prerequisite for subsequent installations.  
2. **Required Output Priority:** The final installation must target the required output (`pdf_ready`) to trigger submission. This aligns with the observed trajectory where `install_pdf` (step 6) precedes `submit_installation` (step 7).  
3. **Resource Management:** Monitor work units and remaining calls to avoid irreversible failures. Each installation consumes one work unit, and submission costs none.  

**Applicability:**  
- Valid for workflows requiring multiple component installations to achieve a single output (e.g., `pdf_ready`).  
- Assumes dependencies between components (e.g., `runtime_ready` enabling later steps) are inferred from the observed sequence.  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out reordering independent installations (e.g., installing `install_print` or `install_export` before `install_layout`). The observed sequence may reflect one valid path among others.  
- **Prerequisite Ambiguity:** While `runtime_ready` is installed first, its necessity for other components (e.g., `layout_ready`, `text_ready`) is not explicitly stated.  

**Caveats:**  
- A single trajectory cannot confirm universal dependency rules. For instance, `install_font` might be optional in other contexts.  
- Submission is contingent on all required outputs being present, not just the target (`pdf_ready`). The observed success relies on all six outputs (`font_ready`, `glyph_ready`, `layout_ready`, `pdf_ready`, `runtime_ready`, `text_ready`) being available.  

**Preserved Alternatives:**  
- Other component orders (e.g., installing `install_preview` early) might still succeed if they meet implicit dependencies.  
- The role of `install_raster` or `install_screen` remains untested in this instance.  

This skill emphasizes observed patterns but avoids overgeneralizing to untested scenarios.
</trajectory_skill>

<trajectory_skill id="CU03-R10">


### Skill: PDF Installation Prerequisite Dependency  
**Supported Rules**:  
- **Install PDF requires prior installation of dependent components** (e.g., `layout_ready`, `export_ready`, or others not explicitly listed).  
- **Missing prerequisites void the installation attempt** (as evidenced by the `candidate_void` failure in the trajectory).  
- **Independent installations may be reordered**, but dependencies must be resolved before final steps.  

**Applicability**:  
This rule applies when the target output (`pdf_ready`) fails due to a prerequisite check. The evidence rules out installing `pdf_ready` without verifying required components (e.g., `layout_ready` or `export_ready`), as seen in the trajectory’s failed `install_pdf` step.  

**Unresolved Cases**:  
- The exact prerequisite(s) for `pdf_ready` are unspecified in the tools’ descriptions, leaving alternative explanations (e.g., `layout_ready`, `raster_ready`, or others).  
- The starting stock included `runtime_ready`, but this does not confirm it is a prerequisite for `pdf_ready`.  

**Preserved Alternatives**:  
- The failure could stem from untested dependencies (e.g., `layout_ready` or `screen_ready`).  
- The `runtime_ready` component might be a prerequisite, but this is not explicitly stated.  

**Action Guidance**:  
Before installing `pdf_ready`, inspect `available_outputs` to confirm all required components are present. If missing, install dependencies first. This avoids voiding the image and ensures successful submission.
</trajectory_skill>

<trajectory_skill id="CU03-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules**:  
1. **Prerequisite Installation**: To achieve `preview_ready`, install components in the sequence: `runtime`, `glyph`, `font`, `raster`, `screen`, and `preview`. This order aligns with the observed trajectory where each step incrementally adds outputs without voiding the image.  
2. **Independent Installations**: Components like `runtime`, `glyph`, and `font` are installed independently of the target output (`preview_ready`), suggesting they may be prerequisites or dependencies for the final installation.  
3. **Submission Condition**: Submit only after all required outputs (including non-target components) are installed, as the trajectory shows submission occurs after `preview_ready` is added.  

**Unresolved Cases**:  
- **Dependency Verification**: The evidence does not explicitly confirm whether `preview_ready` depends on earlier components (e.g., `screen` or `raster`). Alternative explanations include: (a) these components are unrelated but installed for unrelated tasks, or (b) they are prerequisites for `preview_ready`.  
- **Order Flexibility**: The observed sequence may not be the only valid path. For example, installing `preview` before `screen` or `raster` could still succeed if dependencies are met, but this was not tested in the trajectory.  

**Evidence-Ruled Out**:  
- Installing `preview` without prior components (e.g., skipping `screen` or `raster`) would void the image, as per the rule that missing prerequisites end the order. The trajectory’s success confirms that prior components were necessary.  

**Alternative Explanations**:  
- The sequence could reflect a fixed dependency chain (e.g., `preview` requires `screen` and `raster`).  
- The order might be arbitrary, with `preview_ready` being the sole required output, and other components installed for unrelated purposes.  

This skill applies to cases where the target output requires a specific sequence of installations, but it does not establish an absolute rule for all scenarios.
</trajectory_skill>

<trajectory_skill id="CU03-R12">


### Skill: Prerequisite Validation for Preview Installation  
**Supported Rules:**  
- **Dependency Check:** Install `preview_ready` only after confirming all prerequisites (e.g., `layout_ready`, `text_ready`, or others) are present in `available_outputs`.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image, so validate dependencies before installation.  
- **Resource Management:** Use `inspect` to verify `available_outputs` and `remaining_calls` before proceeding.  

**Applicability:**  
This rule applies when the target output (`preview_ready`) requires unobserved dependencies. The trajectory shows `install_preview` failed due to a prerequisite missing, even though `text_ready` was installed.  

**Unresolved Cases:**  
- **Untested Possibility:** The failure could stem from an unlisted dependency (e.g., `layout_ready` or `export_ready`).  
- **Evidence-Ruled Out:** The failure was not caused by already installed components (e.g., `runtime_ready` or `text_ready`).  

**Preserved Alternatives:**  
- The missing prerequisite might be a component not explicitly mentioned in the trajectory (e.g., `layout_ready`).  
- The failure could also relate to resource limits (e.g., work units) rather than dependencies, though the observation explicitly cites a prerequisite issue.  

**Action Guidance:**  
Use `inspect` to confirm `available_outputs` before attempting `install_preview`, ensuring all required components are present.
</trajectory_skill>

<trajectory_skill id="CU03-R13">


### Provisional Skill: Print Installation Workflow  
**Supported Rules:**  
- Install components in the sequence: `Runtime → Glyph → Font → Raster → Print` to achieve `print_ready`.  
- Submit the installation only after all required outputs (including `print_ready`) are available.  
- Each installation consumes one work unit, and the order of independent installations may be reordered.  

**Observations:**  
- The trajectory successfully installs `print_ready` after sequentially installing prerequisite components (Runtime, Glyph, Font, Raster), suggesting a dependency chain.  
- No irreversible failures occurred, but the example does not confirm whether these components are strictly required or if alternative sequences could also work.  

**Unresolved Cases:**  
- **Untested Possibility:** `Print` might require additional components (e.g., `Layout`, `Text`) not explicitly installed in this case.  
- **Evidence Rules Out:** Installing `Print` without prior components (e.g., skipping `Runtime`) would likely fail, but this was not tested here.  

**Note:** This workflow is provisional and applies to the specific conditions of this instance. Alternative sequences or dependencies may exist but are not validated by the provided evidence.
</trajectory_skill>

<trajectory_skill id="CU03-R14">


### Provisional Skill: Print Installation Dependency Chain  
**Supported Rules:**  
1. **Prerequisite Order:** `install_glyph` → `install_font` → `install_raster` → `install_print` are required to install `print_ready`.  
   - Observed in trajectory: Steps 1–4 sequentially install these components, culminating in `print_ready` (step 4).  
   - **Applicability:** Valid for achieving `print_ready` in this instance.  

2. **Independent Legal Installations:** Components like `install_pdf` may be reordered or skipped if not required by the target output (`print_ready`).  
   - **Untested Possibility:** `install_pdf` might depend on uninstalled components (e.g., `layout_ready`, `text_ready`), but this is irrelevant to the task.  
   - **Evidence Rules Out:** `install_pdf` failure (step 5) does not invalidate prior steps, as the task only required `print_ready`.  

**Unresolved Cases:**  
- The failure of `install_pdf` (step 5) may indicate missing prerequisites (e.g., `layout_ready`), but this is unrelated to the task’s success.  
- No evidence confirms or denies whether `install_print` requires additional components beyond `glyph`, `font`, and `raster`.  

**Preserved Alternatives:**  
- The sequence `glyph → font → raster → print` is sufficient for this task, but other dependency orders (e.g., `raster → glyph → font`) might also work.  
- `install_pdf` could succeed if its prerequisites are met, but this is outside the scope of the current target (`print_ready`).  

**Conclusion:** The trajectory confirms that installing `print_ready` requires prior installation of `glyph`, `font`, and `raster`, but no definitive rule exists for all cases.
</trajectory_skill>

<trajectory_skill id="CU03-R15">


### Provisional Skill: Sequential Component Installation for Raster Readiness  
**Supported Rules**:  
1. **Component Dependencies**: Installing `runtime_ready`, `glyph_ready`, `font_ready`, and `raster_ready` in sequence is a valid path to achieve `raster_ready` for submission.  
2. **Prerequisite Validation**: Each installation step adds a new output to `available_outputs`, ensuring no missing prerequisites exist when installing subsequent components.  
3. **Submission Trigger**: Once `raster_ready` is installed, submission is valid if all required outputs (here, only `raster_ready`) are present.  

**Observations Established**:  
- The trajectory confirms that installing `runtime`, `glyph`, `font`, and `raster` components sequentially, followed by submission, results in an accepted outcome.  
- The `available_outputs` list grows incrementally, indicating no prerequisite conflicts in this order.  
- The `required_output` (`raster_ready`) is achieved by the fourth step, and submission succeeds without voiding the image.  

**Untested Possibilities**:  
- **Alternative Order**: Installing `raster_ready` before other components (e.g., `runtime`) may or may not work; this sequence is untested.  
- **Subset Installation**: Whether `runtime`, `glyph`, or `font` are strictly required for `raster_ready` remains unresolved; the evidence does not confirm or deny dependencies.  

**Ruled-Out Cases**:  
- **Invalid Order**: Installing a component already in `available_outputs` (e.g., reinstalling `runtime`) would void the image, but this was not attempted in the trajectory.  
- **Missing Prerequisites**: No step failed due to missing prerequisites, suggesting the sequence adheres to valid dependencies.  

**Alternative Explanations**:  
- The success could stem from the absence of dependencies between components (e.g., `raster_ready` requiring none of the earlier components).  
- The `submit_installation` tool may accept partial installations if the `required_output` is met, though this is not explicitly stated in the rules.  

**Applicability**: This skill applies to work orders requiring `raster_ready` as the sole `required_output`, but may not generalize to scenarios with additional dependencies.
</trajectory_skill>

<trajectory_skill id="CU03-R16">


### Skill: Raster Installation with Preview Dependency Caution  
**Supported Rules:**  
1. **Required Output Focus:** Install only components necessary for the target output (`raster_ready`).  
2. **Prerequisite Validation:** Ensure all dependencies for a component are met before installation (e.g., `preview` may require unobserved components).  
3. **Single-Use Constraint:** Installing an already-ready component or one with missing prerequisites voids the image, ending the order.  

**Applicability:**  
- **Validated:** Installing `raster` after `layout`, `text`, `font`, `glyph`, and `runtime` is permissible if `raster_ready` is the sole required output.  
- **Unresolved:** The failure of `install_preview` (step 6) indicates a missing prerequisite, but the exact dependency (e.g., `export`, `print`, or an unlisted component) remains undetermined.  

**Untested Possibility:**  
- `preview` might require an uninstalled component (e.g., `export` or `screen`) or a specific installation order not observed in this trajectory.  

**Evidence Rules Out:**  
- Installing `preview` after `raster_ready` is invalid in this context due to a missing prerequisite, even though `raster_ready` was successfully installed.  

**Preserved Alternatives:**  
- In other scenarios, `preview` might install successfully if its dependencies are met.  
- The trajectory confirms that `raster_ready` can be achieved independently of `preview`, making it unnecessary for the task.  

**Action Guidance:**  
Avoid installing `preview` unless its prerequisites are explicitly confirmed. Prioritize the required output (`raster_ready`) and verify component readiness via `inspect` before proceeding.
</trajectory_skill>

<trajectory_skill id="CU03-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness

**Supported Rules:**  
1. **Dependency Order:** To achieve `screen_ready`, install `runtime`, `glyph`, `font`, `raster` before `screen`. This sequence was observed in a successful trajectory.  
2. **Component Reuse:** Reuse outputs from prior installations (e.g., `runtime_ready` enables subsequent steps).  
3. **Submission Condition:** Submit only when all required outputs (`screen_ready`) are present, confirmed by `available_outputs` inclusion.  

**Applicability:**  
- Valid for work orders requiring `screen_ready` as the sole output.  
- Assumes no explicit dependency rules between components (e.g., `screen` may depend on `raster` or `font` implicitly).  

**Unresolved Cases:**  
- **Alternative Paths:** Could `screen_ready` be achieved without `runtime`, `glyph`, or `font`? The evidence does not rule this out, as dependencies are not explicitly defined.  
- **Order Flexibility:** The trajectory reordered installations, but success was tied to the observed sequence. Other orders may work, but this path is validated here.  

**Evidence-Ruled Out:**  
- Installing `screen` without prior components (e.g., skipping `raster`) would void the image, as seen in the context's "single-use" rule.  

**Preserved Alternatives:**  
- The trajectory’s success does not confirm dependencies; it only demonstrates one valid path. Other sequences (e.g., installing `screen` first) may fail or succeed based on hidden rules.  

**Note:** This skill is provisional and applies only to the observed case. Generalization requires further validation.
</trajectory_skill>

<trajectory_skill id="CU03-R18">


### Provisional Skill: Screen Installation Prerequisites  
**Supported Rules**:  
- **Dependency Rule**: Installing `screen_ready` requires prerequisite components (e.g., `layout_ready`, `text_ready`, or `runtime_ready`) to be installed first.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image and ends the order.  

**Observations**:  
- In the trajectory, `install_screen` failed with `missing_processing_prerequisite` after `font_ready`, `glyph_ready`, and `runtime_ready` were installed.  
- The starting stock included `runtime_ready`, but `layout_ready` or `text_ready` (common dependencies for screen rendering) were not installed.  

**Untested Possibility**:  
- The exact prerequisite for `screen_ready` may vary (e.g., `layout_ready` vs. `text_ready`). Further testing is needed to confirm dependencies.  

**Evidence Rules Out**:  
- Installing `screen_ready` without `layout_ready` or `text_ready` (or other required components) results in a failed installation.  

**Alternative Explanations**:  
- The failure could stem from unobserved dependencies (e.g., `export_ready` or `preview_ready`).  
- The `runtime_ready` component might not suffice as a standalone prerequisite for `screen_ready`.  

**Applicability**:  
This rule applies to work orders requiring `screen_ready` where dependencies are not explicitly listed. Always inspect available outputs before installing `screen_ready`.
</trajectory_skill>

<trajectory_skill id="CU03-R19">


### Provisional Skill: Sequential Component Installation for Text Readiness  
**Supported Rule**: To achieve `text_ready`, install components in the order `runtime`, `glyph`, `font`, and `text`, followed by submission. This sequence ensures all prerequisites are met without conflicts, as observed in the trajectory.  
**Applicability**: Valid for work orders requiring `text_ready` where components are supplier-locked and no explicit dependencies are stated.  
**Unresolved Cases**:  
- **Alternative Order**: Installing `text` first might succeed if dependencies (e.g., `font` or `glyph`) are implicitly required but not explicitly enforced in the rules.  
- **Resource Constraints**: The example used 11 work units, but the trajectory’s success does not confirm whether fewer units could suffice in other cases.  
**Evidence Rules Out**:  
- Installing `text` without prior `font`/`glyph` installation would void the image (per "single-use" and "missing prerequisite" rules).  
- Submitting before `text_ready` is untested but invalid per the "submit when every requested output is ready" instruction.  

This skill preserves flexibility for independent operations while aligning with observed success.
</trajectory_skill>

<trajectory_skill id="CU03-R20">


### Skill: Text Installation Dependency  
**Supported Rules**:  
- **Install Text** requires **Font** and **Glyph** components to be installed first.  
- **Runtime** is a prerequisite for the entire installation process (already provided in starting_stock).  
- Installing **Text** produces **text_ready** only if **Font**, **Glyph**, and **Runtime** are present.  
- **Screen** installation (or other components) may fail if prerequisites are unmet, but this does not invalidate prior steps.  

**Applicability**:  
- Valid for work orders requiring **text_ready** as the target output.  
- Assumes **starting_stock** includes **runtime_ready** (as in this case).  

**Unresolved Cases**:  
- The failure during **Screen** installation (step 4) suggests missing prerequisites for that component, but this does not affect the validity of **Text** installation.  
- No evidence confirms whether **Text** requires additional components beyond **Font**, **Glyph**, and **Runtime**.  

**Observations**:  
- **text_ready** was achieved after installing **Font**, **Glyph**, and **Runtime**.  
- **Screen** installation failed due to a voided candidate, indicating a separate dependency issue.  

**Preserved Alternatives**:  
- **Text** might require other components (e.g., **Layout** or **Preview**) in different contexts.  
- The failure during **Screen** installation could stem from resource limits (e.g., work units) rather than missing dependencies.
</trajectory_skill>