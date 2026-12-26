<trajectory_skill id="CU02-R01">


### Skill: Sequential Component Installation for Export Readiness  
**Supported Rules:**  
- **Prerequisite Installation:** To achieve `export_ready`, all components listed in the trajectory (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, `export`) must be installed sequentially. This aligns with the observed steps where each installation added a new output, incrementally building toward the final goal.  
- **Independent Reordering:** While the trajectory follows a specific order, the common instructions allow reordering independent installations. However, this instance adheres to a linear sequence, suggesting that dependencies (explicit or implicit) may exist between components.  
- **Submission Condition:** All required outputs (`export_ready`) must be present before submission. The trajectory confirms this by installing all components prior to calling `submit_installation`.  

**Unresolved Cases:**  
- **Dependency Verification:** The evidence does not explicitly confirm whether components like `runtime` or `pdf` are direct prerequisites for `export_ready`. The observed success may stem from a chain of dependencies or coincidental order.  
- **Alternative Orders:** While the trajectory’s sequence works, other valid orders (e.g., installing `pdf` before `layout`) could also succeed, as the problem allows reordering independent installations.  

**Observations:**  
- The trajectory’s steps incrementally added outputs (`runtime_ready`, `glyph_ready`, etc.), with no irreversible failures, confirming the validity of the sequence.  
- The final submission was accepted, validating that all components were installed correctly.  

**Untested Possibility:**  
A different installation order (e.g., `install_pdf` first) might still succeed, but this case does not rule out or confirm such alternatives. The evidence supports the given sequence but does not exclude others.
</trajectory_skill>

<trajectory_skill id="CU02-R02">


### Skill: Export Installation Prerequisites  
**Supported Rules:**  
- **Dependency Check:** Installing `export_ready` requires prerequisite components not explicitly listed in the trajectory.  
- **Prerequisite Failure:** The attempt to install `export_ready` failed due to a missing processing prerequisite, indicating that dependencies (e.g., `layout_ready`, `text_ready`, or others) were unmet.  
- **Independent Installations:** Components like `glyph_ready` and `raster_ready` can be installed independently but do not satisfy the dependency chain for `export_ready`.  

**Observations:**  
- The trajectory shows `install_export` failed with `missing_processing_prerequisite` after installing `glyph_ready` and `raster_ready`.  
- Starting stock included `runtime_ready`, but this was insufficient for `export_ready`.  
- The failure rules out `export_ready` being installable without additional components, but does not specify which ones.  

**Unresolved Cases:**  
- The exact prerequisite(s) for `export_ready` remain undetermined.  
- Alternative explanations include missing components like `layout_ready`, `text_ready`, or others not observed in the trajectory.  

**Applicability:**  
This skill applies to any instance where `export_ready` is required, emphasizing the need to verify dependencies before installation. The failure in this case demonstrates that `export_ready` cannot be installed in isolation.  

**Caveats:**  
A single failure does not confirm all prerequisites; further testing is required to identify the exact dependency chain.
</trajectory_skill>

<trajectory_skill id="CU02-R03">


### Provisional Skill: Font Installation as Primary Target  
**Supported Rules:**  
1. **Direct Installation of Required Output:** The target output (`font_ready`) can be installed directly without prerequisites, as demonstrated by the successful trajectory where `install_font` was executed after unrelated components (`runtime_ready`, `glyph_ready`).  
2. **Independent Installations May Be Reordered:** Non-dependent components (e.g., `runtime`, `glyph`) can be installed in any order, as the trajectory shows no irreparable failure from installing them before `font`.  
3. **Submission Depends on Completeness:** `submit_installation` is valid only when all required outputs (here, `font_ready`) are present, as evidenced by the accepted outcome.  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The trajectory does not confirm whether `font_ready` requires prior installations (e.g., `runtime` or `glyph`). While the sequence worked, this does not rule out potential dependencies in other contexts.  
- **Work Unit Allocation:** The use of 3 work units (11 → 8) for installations suggests resource management is critical, but the exact thresholds for failure remain untested.  

**Caveats:**  
- A single successful trajectory cannot confirm universal rules (e.g., "Font always requires Runtime").  
- Alternative explanations (e.g., `font_ready` indirectly relying on `glyph_ready`) remain possible but are not invalidated by this case.  

**Observations:**  
- `install_font` succeeded without explicit prerequisites, but prior installations (`runtime`, `glyph`) were executed without conflict.  
- Submission was accepted only after `font_ready` was available, aligning with the required output.
</trajectory_skill>

<trajectory_skill id="CU02-R04">


### Provisional Skill: Font Installation Completes Independently  
**Supported Rules**:  
1. **Font Installation Success**: Installing the `install_font` tool produces `font_ready` without requiring prior steps beyond those explicitly listed in the starting_stock (e.g., `runtime_ready`). This is confirmed by the trajectory, where `font_ready` becomes available after step 2.  
2. **Prerequisite Independence**: The `font_ready` output does not depend on components like `text_ready` or `glyph_ready`, as the trajectory shows `font_ready` is achievable standalone.  
3. **Failure Isolation**: Installing `install_pdf` in step 4 triggers a `candidate_void` due to a missing prerequisite, which does not invalidate earlier steps (e.g., `font_ready` remains valid). This rules out a dependency chain between `font_ready` and `pdf_ready`.  

**Unresolved Cases**:  
- **PDF Prerequisite**: The failure to install `pdf_ready` (step 4) suggests an untested possibility that `pdf_ready` requires an unlisted component or resource (e.g., `layout_ready` or `raster_ready`). However, this does not affect the validity of `font_ready`.  
- **Ordering Flexibility**: While the trajectory installs `glyph_ready` and `text_ready` before `pdf_ready`, the common_instructions note that independent installations may be reordered. This preserves alternative explanations for step sequence choices.  

**Observations**:  
- The `font_ready` output is confirmed as functional and meets the required_output goal.  
- The failure in step 4 does not retroactively invalidate prior steps, as the `candidate_void` applies only to the PDF installation.  
- No evidence exists to suggest `font_ready` requires additional components beyond those already in starting_stock.  

**Applicability**: This skill applies to work orders where the sole required_output is `font_ready`, and no other components (like `pdf_ready`) are needed. If other components are required, their prerequisites must be separately validated.
</trajectory_skill>

<trajectory_skill id="CU02-R05">


### Provisional Skill: Glyph Installation Dependency  
**Supported Rule**: Installing the `Runtime` component is a prerequisite for successfully installing the `Glyph` component in this instance.  
**Applicability**: This rule applies to the specific case where the target output is `glyph_ready`, and the starting state has no pre-installed components. The observed trajectory shows that installing `Runtime` (step 1) enables the subsequent installation of `Glyph` (step 3).  
**Unresolved Cases**:  
- **Untested Possibility**: Other component dependencies (e.g., `Font`, `Text`) might also be required for `Glyph` in different scenarios.  
- **Ruled Out**: Installing `Glyph` without first installing `Runtime` would void the image (as seen in the trajectory's irreversible failure mechanism).  
**Preserved Alternatives**: The order of independent installations (e.g., `Font` or `Preview`) may still be reordered, but `Runtime` appears critical for `Glyph` in this context.  
**Note**: This rule is provisional and derived from a single example; it does not generalize to all workflows.
</trajectory_skill>

<trajectory_skill id="CU02-R06">


### Provisional Skill: Glyph Installation and Dependency Management  
**Supported Rules:**  
1. **Install Glyph independently**: The `install_glyph` tool can be used directly if `runtime_ready` (or other starting_stock components) is already present, as demonstrated in the trajectory.  
2. **Prerequisite validation**: Installing subsequent components (e.g., `install_preview`) may fail if dependencies are unmet, even if earlier steps succeed.  
3. **Submission conditional on required_output**: The task succeeds only if `glyph_ready` is achieved, but submission is blocked if unrelated failures (e.g., `install_preview`) occur.  

**Observations:**  
- `install_glyph` succeeded without additional prerequisites, confirming it can be installed directly.  
- `install_preview` failed due to a "missing_processing_prerequisite," suggesting dependencies not explicitly stated in the rules.  
- The trajectory shows that installing `glyph_ready` alone meets the task's required_output, but the order was terminated prematurely due to unrelated failures.  

**Unresolved Cases:**  
- The exact dependency causing `install_preview` failure is untested (could be a missing component or resource).  
- The task’s success hinges on `glyph_ready`, but the submission step was not executed due to downstream errors.  

**Alternative Explanations:**  
- The failure might stem from an unlisted prerequisite for `install_preview` (e.g., a missing component like `layout_ready`).  
- The system might prioritize submission only when all installed components are valid, not just the required_output.  

This skill emphasizes isolating successful steps while acknowledging potential untested dependencies in later components.
</trajectory_skill>

<trajectory_skill id="CU02-R07">


### Provisional Skill: Sequential Component Installation for Layout Readiness

**Supported Rules:**  
1. **Dependency Order:** To achieve `layout_ready`, install `runtime`, `glyph`, `font`, and `text` components before installing `layout`. This sequence was validated in the trajectory, as each step added a prerequisite for subsequent installations.  
2. **Single-Use Installation:** Installing a component that is already ready or missing prerequisites voids the image. The trajectory avoided this by installing components in order, ensuring no redundant or premature steps.  
3. **Submission Condition:** Submit only when `layout_ready` is available, confirmed by the final step in the trajectory.  

**Applicability:**  
This sequence applies to work orders requiring `layout_ready` as the target output. It assumes that `layout` depends on `runtime`, `glyph`, `font`, and `text` (as inferred from the trajectory's success).  

**Unresolved Cases:**  
- **Alternative Orders:** The trajectory does not test whether other sequences (e.g., installing `layout` after `runtime` and `glyph` but not `font` or `text`) could also work. Dependencies might vary across instances.  
- **Prerequisite Scope:** The evidence does not explicitly confirm whether `layout` requires all four components (`runtime`, `glyph`, `font`, `text`) or if some are optional.  

**Cited Observations:**  
- Step 1–5 installed `runtime`, `glyph`, `font`, `text`, and `layout` sequentially, with each step adding a new output to `available_outputs`.  
- Step 6 submitted successfully after `layout_ready` was available, confirming the sequence's validity.  

**Untested Possibilities:**  
- Installing `layout` without `text` or `font` (e.g., directly after `runtime` and `glyph`).  
- Reordering components (e.g., `font` before `glyph`).  

This skill is provisional and should be adapted to new contexts where dependencies may differ.
</trajectory_skill>

<trajectory_skill id="CU02-R08">


### Provisional Skill: **Install Required Component First, Verify Dependencies for Additional Installations**

**Supported Rules:**  
1. **Install the required output directly** (e.g., `layout_ready`) to meet the task goal without unnecessary steps.  
2. **Avoid installing unneeded components** (e.g., `raster`, `preview`) that may introduce dependencies or prerequisites not aligned with the task's required_output.  
3. **Check for prerequisites** before installing components that depend on others (e.g., `preview` may require `layout_ready` or other components not explicitly listed in the task).  

**Applicability:**  
- This rule applies when the task specifies a single required_output (e.g., `layout_ready`). Installing unrelated components (e.g., `font`, `text`, `raster`, `preview`) risks triggering unmet dependencies, leading to irreversible failures (e.g., `candidate_void`).  
- The evidence confirms that `layout_ready` was successfully installed (Step 4), but subsequent steps (e.g., `install_raster`, `install_preview`) introduced prerequisites not accounted for, causing the task to fail.  

**Unresolved Cases:**  
- **Untested Possibility:** The `preview` component might require `layout_ready` as a prerequisite, but the task did not specify this dependency. Installing `layout_ready` alone may not suffice for submission if other components (e.g., `raster`, `preview`) are implicitly required.  
- **Evidence Rules Out:** The failure was not due to missing `layout_ready` (which was installed) but due to unrelated installations (e.g., `raster`, `preview`) that introduced unmet dependencies.  

**Preserved Alternatives:**  
- The task could have succeeded if only `layout_ready` was installed, bypassing unnecessary steps.  
- The `preview` failure might stem from a hidden dependency (e.g., `raster_ready` or `font_ready`) not explicitly documented in the task rules.  

**Observations:**  
- `layout_ready` was successfully installed (Step 4) and remained available in `available_outputs`.  
- The final failure occurred during `install_preview` (Step 6), indicating the task's failure was unrelated to the required_output but tied to additional installations.  
- The `candidate_void` status in Step 6 confirms the irreversible failure due to unmet prerequisites, not the absence of `layout_ready`.  

**Conclusion:**  
The task's failure was caused by installing components beyond the required_output, which triggered untested dependencies. The skill emphasizes installing only the required component and verifying dependencies for optional installations to avoid irreversible errors.
</trajectory_skill>

<trajectory_skill id="CU02-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules**:  
1. **Component Dependency Chain**: Install components in the order `runtime → glyph → font → text → layout → pdf` to ensure prerequisites are met for `pdf_ready`.  
2. **Single-Use Installation**: Each component must be installed exactly once; reinstallation or skipping steps voids the image.  
3. **Submission Condition**: Submit only after all required outputs (`pdf_ready`) are installed and no work units are consumed.  

**Applicability**:  
- Valid for work orders requiring `pdf_ready` as the sole output.  
- Assumes no prior components in `starting_stock` (as in the example).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out other installation sequences (e.g., installing `layout` before `text`).  
- **Implicit Dependencies**: The trajectory assumes `pdf_ready` depends on prior components, but the rules permit independent reordering.  

**Observations**:  
- Each step added a new output (`runtime_ready`, `glyph_ready`, etc.), confirming successful installation.  
- Submission succeeded after `pdf_ready` was installed, validating the final step.  

**Untested Possibility**:  
- A different order (e.g., `font → runtime → pdf`) might also achieve `pdf_ready`, but this requires verification.  

**Note**: This skill is provisional and applies only to the observed scenario. Generalization requires further validation.
</trajectory_skill>

<trajectory_skill id="CU02-R10">


### Skill: Prerequisite Validation for PDF Installation  
**Supported Rules**:  
- **Dependency Check**: Installing `pdf_ready` requires all prerequisite components (e.g., `layout_ready`, `text_ready`, or others) to be installed first.  
- **Irreversible Failure**: Attempting to install `pdf_ready` without meeting prerequisites voids the image and ends the order.  

**Observations**:  
- The trajectory shows `install_pdf` failed due to a `missing_processing_prerequisite` error after installing `glyph_ready`, `raster_ready`, and `runtime_ready`.  
- The starting stock included `runtime_ready`, but no other components listed as prerequisites for `pdf_ready` were installed.  

**Untested Possibility**:  
- The exact prerequisites for `pdf_ready` are not explicitly defined in the context, leaving ambiguity about which components are required.  

**Evidence Rules Out**:  
- Installing `pdf_ready` without verifying prerequisites (e.g., `layout_ready` or `text_ready`) leads to failure.  

**Alternative Explanations**:  
- The failure could be due to missing components like `layout_ready` or `text_ready`, or an unlisted dependency.  
- The order of installation (e.g., installing `layout` before `pdf`) might be critical but unverified.  

**Action Guidance**:  
- Always inspect available outputs before installing `pdf_ready` to confirm all prerequisites are met.  
- Reorder installations to address dependencies explicitly.
</trajectory_skill>

<trajectory_skill id="CU02-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness

**Supported Rules:**  
1. **Dependency Chain:** To achieve `preview_ready`, install components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `screen`, then `preview`. This order ensures all prerequisites for `preview_ready` are met incrementally.  
2. **Single-Use Constraint:** Installing a component that is already ready voids the image. Thus, each step in the trajectory installs a previously unready component, avoiding irreversible failure.  
3. **Resource Management:** Each installation consumes one work unit, reducing the remaining budget. The trajectory uses 6 work units (initial 11 → final 4), leaving sufficient units for submission.  

**Observations:**  
- The trajectory successfully builds up `available_outputs` step-by-step, culminating in `preview_ready` before submission.  
- No irreversible failures occurred, confirming valid installation order and resource allocation.  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out other sequences (e.g., installing `preview` earlier if dependencies are met). However, the trajectory’s success does not confirm this as a general rule.  
- **Implicit Dependencies:** The need to install non-`preview` components (e.g., `runtime`, `font`) may stem from hidden system requirements, but the problem statement does not explicitly define these dependencies.  

**Caveats:**  
- A single successful trajectory cannot establish an "always" rule. Other orders may work, but this example does not test them.  
- The `submit_installation` step succeeds only when all required outputs (including non-`preview` components) are ready, implying potential interdependencies not explicitly stated in the task.  

**Applicability:**  
This skill applies to work orders requiring `preview_ready` where component dependencies are unlisted but incrementally satisfied through sequential installation.
</trajectory_skill>

<trajectory_skill id="CU02-R12">


### Provisional Skill: Dependency Verification for Preview Installation  
**Supported Rules**:  
1. **Prerequisite Check**: Before installing `preview_ready`, ensure all required components (e.g., `layout_ready`, `export_ready`, or others) are installed. The failure in this case confirms that `preview_ready` depends on components not included in the initial steps (Font, Glyph, Text, Runtime).  
2. **Order of Operations**: Independent installations (e.g., `install_font`, `install_glyph`) may be reordered, but critical dependencies must be resolved before attempting the final step.  

**Observations**:  
- The trajectory failed at `install_preview` due to a `missing_processing_prerequisite`, indicating a dependency gap.  
- Available outputs before failure: `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready` (no `layout_ready` or `export_ready`).  
- The starting stock included only `runtime_ready`, and no other components were pre-installed.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisite for `preview_ready` is unknown (could be `layout_ready`, `export_ready`, or another component).  
- **Evidence Rules Out**: The existing components (Font, Glyph, Text, Runtime) alone are insufficient for `preview_ready`.  

**Action Guidance**:  
Install missing prerequisites (e.g., `layout_ready` or `export_ready`) before attempting `install_preview`. Reuse completed outputs and avoid redundant steps. Submit only when all required outputs (including prerequisites) are ready.
</trajectory_skill>

<trajectory_skill id="CU02-R13">


### Provisional Skill: Print Installation Dependency Sequence  
**Supported Rule**: To achieve `print_ready`, the components `runtime_ready`, `glyph_ready`, and `raster_ready` must be installed prior to `print_ready`. This sequence was observed in the trajectory, where each step added a prerequisite component before installing `print_ready`.  

**Observations**:  
- The trajectory successfully installed `runtime_ready` (Step 1), `glyph_ready` (Step 2), `raster_ready` (Step 3), and `print_ready` (Step 4) in sequence.  
- Each installation step increased the `process_score` and confirmed the component’s availability in `available_outputs`.  
- The final submission accepted the `print_ready` output, validating the sequence.  

**Untested Possibilities**:  
- **Alternative Order**: The rules allow reordering independent installations, but this trajectory does not confirm whether `print_ready` could be installed earlier if prerequisites were met.  
- **Implicit Dependencies**: The evidence does not explicitly state whether `runtime`, `glyph`, or `raster` are prerequisites for `print`. The observed success may reflect a valid dependency or a coincidental order.  

**Resolved Cases**:  
- **Invalid Order**: Installing `print_ready` without prior components (e.g., skipping `runtime`) would void the image, as per the rules. This case did not occur.  

**Unresolved Cases**:  
- **Prerequisite Verification**: The trajectory does not explicitly confirm whether `runtime`, `glyph`, or `raster` are mandatory for `print`. Other sequences might achieve `print_ready` without these components, but this cannot be ruled out based on the evidence.  

**Applicability**: This rule applies to the observed trajectory but does not generalize to all scenarios. Independent installations may require different sequences depending on hidden dependencies.
</trajectory_skill>

<trajectory_skill id="CU02-R14">


### Provisional Skill: Print Installation Dependency  
**Supported Rules:**  
- **Install Print Component First:** The required output `print_ready` must be installed directly via `install_print` before attempting other components.  
- **Avoid Unrelated Installations:** Installing non-essential components (e.g., `preview`) without prerequisites (e.g., `print`) risks voiding the image and failing the task.  
- **Prerequisite Chain:** `print_ready` is independent and does not depend on `preview_ready` or other components listed in the trajectory.  

**Observations:**  
- Steps 1–4 installed `glyph`, `raster`, `font`, and `text` successfully, but none addressed the target `print_ready`.  
- Step 5 failed when attempting `install_preview`, which required an unresolved prerequisite (likely `print_ready` itself).  
- The task failed due to a missing prerequisite for `preview`, not explicitly due to lack of `print_ready`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `install_preview` have succeeded if `print_ready` were installed first? The evidence does not confirm or refute this, as the trajectory terminated prematurely.  
- **Alternative Explanation:** The failure might stem from an implicit dependency between `preview` and `print`, but this is not explicitly stated in the tools' descriptions.  

**Applicability:**  
This skill applies to tasks requiring `print_ready` as the sole target. It rules out using `preview` or other components as substitutes unless their dependencies are explicitly validated.
</trajectory_skill>

<trajectory_skill id="CU02-R15">


### Skill: Raster Installation Dependency  
**Supported Rule**: To successfully install `raster_ready`, the components `runtime_ready` and `glyph_ready` must be installed prior to `raster_ready`. This sequence avoids voiding the image and ensures prerequisites are met.  
**Applicability**: Valid for work orders requiring `raster_ready` where `runtime` and `glyph` components are locked and dependent.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `raster_ready` be installed without `runtime_ready` or `glyph_ready` in other contexts? The evidence here rules out this possibility for the recorded conditions.  
- **Alternative Explanation**: The observed success might depend on implicit dependencies (e.g., `runtime` enabling `glyph` installation), but this is not explicitly stated in the context.  
**Observations**:  
- Installing `runtime` first (step 1) and `glyph` second (step 2) allowed `raster` to be installed third (step 3) without voiding the image.  
- Submission (step 4) succeeded only after all required outputs (`raster_ready`, `glyph_ready`, `runtime_ready`) were present.  
**Limitation**: This rule is provisional and derived from a single trajectory; other workflows or configurations may require different sequences.
</trajectory_skill>

<trajectory_skill id="CU02-R16">


### Provisional Skill: Prerequisite Validation and Target Component Prioritization  
**Supported Rules:**  
1. **Prerequisite Dependency Check:** Installing a component requires verifying that all prerequisite components are already installed. Failure to meet this condition voids the installation attempt (e.g., the failed `install_print` step in the trajectory).  
2. **Target Component Focus:** The work order’s required output (`raster_ready`) must be prioritized over unrelated components (e.g., `print_ready`). Installing non-target components (like `print_ready`) risks wasting work units and obscuring progress toward the goal.  
3. **Single-Use Installation Constraint:** Installing a component that is already available or installing with missing prerequisites permanently voids the image. This applies to all steps, including intermediate components like `font_ready` or `layout_ready`.  

**Observed Validations:**  
- The trajectory’s failure at `install_print` (step 6) confirms that missing prerequisites (likely `raster_ready` or related components) trigger irreversible failure.  
- The absence of `raster_ready` in `available_outputs` after step 5 (despite installing unrelated components) highlights the lack of prioritization for the target output.  

**Unresolved Cases:**  
- **Cause of `install_print` Failure:** The failure could stem from missing prerequisites (e.g., `raster_ready` not being installed) or incompatible dependencies. However, the trajectory does not explicitly test this.  
- **Alternative Path:** Installing `raster_ready` directly (instead of `print_ready`) might have avoided the failure, but this was not attempted in the recorded steps.  

**Preserved Alternatives:**  
- The `print_ready` installation might have required `raster_ready` as a prerequisite, but this was not validated in the trajectory.  
- The sequence of installing non-target components (e.g., `glyph_ready`, `font_ready`) could have been optimized to focus on `raster_ready` earlier.  

**Applicability:** This skill applies to work orders where the required output is explicitly defined (e.g., `raster_ready`) and where intermediate components may introduce unnecessary dependencies or risks.
</trajectory_skill>

<trajectory_skill id="CU02-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install components in the sequence `runtime`, `glyph`, `font`, `text`, `layout`, and `screen` to ensure prerequisites are met for `screen_ready`.  
2. **Single-Use Installation**: Each component installation is irreversible; installing an already-ready component voids the image.  
3. **Submission Condition**: Submit only when `screen_ready` is in `available_outputs` and all required outputs are fulfilled.  

**Applicability**:  
- Valid for work orders requiring `screen_ready` as the target output.  
- Assumes components are supplier-locked and installation order aligns with implicit dependencies (e.g., `runtime` may enable subsequent tools).  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out other valid installation orders if dependencies are explicitly defined (e.g., `layout` might depend on `text` or `font`).  
- **Work Unit Constraints**: The trajectory used 6 work units (initial 11 → final 5), but resource limits could affect feasibility in other scenarios.  

**Tested Possibility**:  
- Installing `runtime` first was critical in this case; its absence would have voided the image (as seen in failed episodes where `runtime` was skipped).  

**Rule Exclusion**:  
- Installing `preview`, `export`, or `print` components is unnecessary for `screen_ready` and would waste work units.  

**Preserved Alternatives**:  
- If `screen_ready` depends on unobserved prerequisites (e.g., `raster` or `pdf`), this sequence might fail. Further evidence is required to confirm dependencies.
</trajectory_skill>

<trajectory_skill id="CU02-R18">


### Skill: Install Screen Requires Precedent Prerequisites  
**Supported Rules**:  
- **Dependency Check**: Install `screen_ready` only after confirming all prerequisites (e.g., `layout_ready`, `text_ready`, or other unobserved components) are present.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image and ends the order.  
- **Prerequisite Scope**: The failure in `install_screen` (step 4) confirms that at least one prerequisite was unmet, though the exact dependency remains unresolved.  

**Observations**:  
- `install_screen` failed with `missing_processing_prerequisite` after installing `glyph_ready` and `raster_ready` (steps 1–3).  
- Starting stock included `runtime_ready`, but no other components were installed prior to the failed attempt.  
- The error rules out installing `screen_ready` without prior steps, but does not specify which missing component caused the failure.  

**Unresolved Cases**:  
- The exact prerequisite(s) for `screen_ready` (e.g., `layout_ready`, `text_ready`, or others) remain undetermined.  
- Independent installations (e.g., `install_layout`, `install_text`) may be required but were not attempted in this trajectory.  

**Applicability**:  
This rule applies to any instance where `screen_ready` is a target output. It emphasizes verifying dependencies before installation, as the failure here demonstrates the irreversible consequence of omitting prerequisites.
</trajectory_skill>

<trajectory_skill id="CU02-R19">


### Provisional Skill: Text Installation Dependency Pattern  
**Supported Rules:**  
1. **Component Prerequisites:** Installing `text_ready` requires prior installation of `runtime_ready`, `glyph_ready`, and `font_ready`. This sequence was observed to enable successful `text_ready` installation in the trajectory.  
2. **Independent Reordering:** While the example follows a specific order, the system allows reordering of independent installations (per `common_instructions`). However, this trajectory demonstrates that installing `runtime`, `glyph`, and `font` before `text` avoids dependency conflicts.  
3. **Single-Use Constraint:** Installing a component that is already ready voids the image. This was avoided in the trajectory by ensuring each component was installed only once and in the correct sequence.  

**Unresolved Cases:**  
- **Alternative Sequences:** The evidence does not confirm whether other installation orders (e.g., `font` before `glyph`) would also succeed.  
- **Implicit Dependencies:** The trajectory assumes `text_ready` depends on the three components, but the system’s rules do not explicitly state this. Future cases may vary.  

**Observations:**  
- The trajectory’s success relied on installing `runtime`, `glyph`, `font`, and `text` in sequence, with each step adding a new `available_output`.  
- Submission succeeded only after all required outputs (including `text_ready`) were present.  

**Ruled Out:**  
- Installing `text_ready` without prior `runtime`, `glyph`, or `font` is invalid in this case (as it would violate the single-use constraint or leave prerequisites missing).  

**Untested Possibility:**  
- A scenario where `text_ready` is installed without `font_ready` or `glyph_ready` (e.g., if those components are not required). This remains unconfirmed but is not ruled out by the current evidence.
</trajectory_skill>

<trajectory_skill id="CU02-R20">


### Skill: Text Installation Completion  
**Supported Rules:**  
1. **Required Output Priority:** Install only components necessary to achieve the required output (`text_ready`). Once `text_ready` is produced, further installations (e.g., `screen_ready`) are unnecessary and may violate constraints.  
2. **Dependency Validation:** Installing a component (e.g., `screen`) requires all its prerequisites to be present. If a prerequisite is missing, the installation voids the image, as seen in the failure.  
3. **Resource Efficiency:** Avoid redundant steps (e.g., installing `screen` after `text_ready` is achieved) to prevent irreversible failures and conserve work units.  

**Applicability:**  
- Valid for tasks where the required output is explicitly defined (e.g., `text_ready`).  
- Applicable when starting_stock includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `screen_ready` have a hidden dependency (e.g., `layout_ready` or `preview_ready`) that was unmet?  
- **Evidence Rules Out:** The failure occurred after `text_ready` was achieved, indicating the error stemmed from an unnecessary installation, not a missing prerequisite for `text_ready`.  

**Preserved Alternatives:**  
- The task might have succeeded if `screen` was omitted.  
- The failure could also result from a misconfigured dependency chain for `screen`, but this is not confirmed.  

**Observations:**  
- `text_ready` was successfully produced after `font_ready`, `glyph_ready`, and `runtime_ready`.  
- Installing `screen` triggered a void, confirming that non-essential installations risk task failure.
</trajectory_skill>