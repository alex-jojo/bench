<trajectory_skill id="CU06-R01">


### Provisional Skill: Sequential Installation for Export Readiness  
**Supported Rules**:  
- **Component Dependency Chain**: Install `export_ready` only after installing `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready` in sequence.  
- **Single-Use Constraint**: Installing a component that is already present voids the image and ends the order.  
- **Submission Trigger**: Submit only when all required outputs (including `export_ready`) are explicitly listed in `available_outputs`.  

**Observations**:  
- The trajectory shows `export_ready` is installed **last** after six prior components, implying a dependency chain not explicitly defined in the rules.  
- All prior installations (runtime, glyph, font, text, layout, pdf) were necessary to avoid voiding the image during `install_export`.  
- The final submission succeeds only after all components are installed, confirming that `export_ready` requires prior components to be present.  

**Untested Possibilities**:  
- Could `export_ready` depend on fewer components (e.g., only `runtime_ready` and `pdf_ready`)? The evidence does not rule this out, as the trajectory’s order may reflect a specific path rather than a strict dependency.  
- Might independent installations (e.g., `install_preview`) be reordered without affecting `export_ready`? The rules allow reordering, but this trajectory’s success depends on the observed sequence.  

**Unresolved Cases**:  
- The exact dependency relationships between components are not specified in the rules, making this a provisional pattern derived from the example.  
- The necessity of installing non-`export` components (e.g., `font_ready`) remains unexplained by the given context.  

This skill applies to the observed case but cannot be generalized as an "always" rule. Alternative explanations (e.g., resource allocation or hidden prerequisites) remain valid.
</trajectory_skill>

<trajectory_skill id="CU06-R02">


### Provisional Skill: Export Installation Prerequisites  
**Supported Rules**:  
- Install `export_ready` only after confirming all required dependencies (e.g., `font_ready`, `glyph_ready`, or other components) are present.  
- The failure in this case rules out the possibility that `font_ready`, `glyph_ready`, or `runtime_ready` alone suffice as prerequisites for `export_ready`.  
- Independent installations (e.g., `install_font`, `install_glyph`) may be reordered, but missing prerequisites (e.g., `layout_ready`, `text_ready`, or unobserved components) will void the installation.  

**Unresolved Cases**:  
- The exact missing prerequisite for `export_ready` remains unidentified. Possible candidates include `layout_ready`, `text_ready`, or an unlisted component.  
- The interaction between `runtime_ready` (supplied initially) and other components (e.g., `font_ready`, `glyph_ready`) may influence dependency resolution.  

**Observations**:  
- `install_glyph` and `install_font` succeeded, adding `glyph_ready` and `font_ready` to `available_outputs`.  
- `install_export` failed with `missing_processing_prerequisite`, indicating an unmet dependency despite the presence of `font_ready`, `glyph_ready`, and `runtime_ready`.  

**Alternative Explanations**:  
- A missing component (e.g., `layout_ready` or `pdf_ready`) could be required for `export_ready`.  
- A dependency chain (e.g., `font_ready` → `layout_ready` → `export_ready`) may exist but was not fulfilled.  
- The failure could stem from an unobserved prerequisite not listed in the available outputs.  

**Action Guidance**:  
- Prioritize inspecting `available_outputs` before installing `export_ready` to verify all potential dependencies.  
- Avoid installing `export_ready` unless all suspected prerequisites are confirmed.
</trajectory_skill>

<trajectory_skill id="CU06-R03">


### Provisional Skill: Sequential Component Installation for Font Readiness  
**Supported Rules:**  
- **Dependency Order:** Installing `runtime_ready` and `glyph_ready` before `font_ready` is observed to succeed in this case. This sequence aligns with the trajectory's successful completion.  
- **Prerequisite Validation:** The installation of `font_ready` requires prior installation of `runtime_ready` and `glyph_ready`, as their absence would void the image (per the rule that missing prerequisites invalidate the state).  
- **Submission Condition:** All required outputs (`font_ready`) must be present in `available_outputs` before `submit_installation` is called.  

**Applicability:**  
This skill applies to work orders requiring `font_ready` as the final output. It assumes dependencies between `runtime`, `glyph`, and `font` components, though the explicit dependency rules are not stated in the context.  

**Unresolved Cases:**  
- **Alternative Orders:** The trajectory does not test installing `font_ready` without prior `runtime`/`glyph` installations. While the observed sequence works, other orders (e.g., installing `font` first) may also succeed or fail, but this is untested.  
- **Independent Installations:** The rule allows reordering independent installations, but the observed sequence suggests a dependency chain.  

**Observations:**  
- The trajectory confirms that installing `runtime`, `glyph`, and `font` in sequence, followed by submission, achieves the goal.  
- No evidence rules out other valid sequences, but the example adheres to the observed order.  

**Caveat:**  
This skill is provisional and applies only to the specific conditions of this instance. Generalization to other work orders requires further testing.
</trajectory_skill>

<trajectory_skill id="CU06-R04">


### Provisional Skill: Font Installation Dependency  
**Supported Rules:**  
- **Install `font_ready` directly after `runtime_ready` is present** (confirmed by step 2 in the trajectory, where `font_ready` was successfully produced without prerequisites).  
- **Avoid installing unrelated components** (e.g., `pdf_ready`) if they are not required for the target output, as they may trigger dependency failures (e.g., step 4 failed due to a missing prerequisite).  

**Observations Established:**  
- The trajectory confirms that `font_ready` can be installed independently when `runtime_ready` is already available.  
- The failure in step 4 (installing `pdf_ready`) was unrelated to the font installation and was caused by an unmet prerequisite, not the font itself.  

**Unresolved Cases:**  
- **Untested possibility:** Could `pdf_ready` have been installed successfully if other components (e.g., `layout_ready`, `export_ready`) were present? The evidence does not confirm or deny this.  
- **Ruled out:** Installing `pdf_ready` is unnecessary for achieving the target output (`font_ready`) and may introduce risks of dependency conflicts.  

**Alternative Explanations:**  
- The failure in step 4 might stem from a missing prerequisite for `pdf_ready` (e.g., `layout_ready` or `raster_ready`), which were not installed.  
- The task could have been completed successfully by stopping after step 2, avoiding the unnecessary `pdf_ready` installation.  

**Applicability:** This skill applies to workflows where the target output is a single component (e.g., `font_ready`) and other installations are optional. It emphasizes prioritizing required components while avoiding unneeded steps that may destabilize the workflow.
</trajectory_skill>

<trajectory_skill id="CU06-R05">


### Provisional Skill: Independent Component Installation and Reordering  

**Supported Rules:**  
1. **Component Installation Independence**: Components can be installed in any order, even if unrelated to the required output. For example, installing `runtime_ready` before `glyph_ready` is permissible.  
2. **Prerequisite-Free Installation**: The required output (`glyph_ready`) can be achieved without explicitly installing components that are not listed as prerequisites (e.g., `runtime_ready` may not be a dependency for `glyph_ready`).  
3. **Submission Validity**: Submitting the work order is valid once all required outputs (e.g., `glyph_ready`) are present, regardless of other installed components.  

**Observations Establish:**  
- The trajectory successfully achieved the target (`glyph_ready`) by installing `runtime_ready` first, then `glyph_ready`, and submitting. This confirms that non-prerequisite components can be installed without invalidating the workflow.  
- The system allows reordering of independent installations (e.g., `install_runtime` followed by `install_glyph`).  

**Untested Possibilities:**  
- **Dependency Existence**: It is possible that `runtime_ready` is a hidden prerequisite for `glyph_ready`, but the evidence does not confirm this. The success of the workflow without explicit dependency checks leaves this open.  
- **Resource Constraints**: The use of 11 work units initially and 9 remaining after submission suggests that resource allocation is not strictly tied to installation order.  

**Evidence Rules Out:**  
- **Installation Order as Mandatory Dependency**: The workflow’s success without `runtime_ready` being a prerequisite (as per the problem’s rules) invalidates the idea that `runtime_ready` is a required dependency for `glyph_ready`.  

**Alternative Explanations:**  
- The system may prioritize flexibility over strict dependency enforcement, allowing independent installations.  
- The `runtime_ready` installation could have been a distractor, unrelated to the target output, yet tolerated by the system.  

This skill emphasizes flexibility in installation sequences while acknowledging unresolved dependency questions.
</trajectory_skill>

<trajectory_skill id="CU06-R06">


### Skill: Targeted Component Installation with Dependency Awareness  
**Supported Rules:**  
1. **Install Only Required Components:** Focus on the explicitly needed output (e.g., `glyph_ready`) and avoid installing unrelated components (e.g., `print_ready`) unless their dependencies are confirmed.  
2. **Check Prerequisites Before Installation:** Ensure all dependencies for a component are met before attempting installation. For example, `print_ready` may require specific pre-installed components not listed in the task.  
3. **Avoid Unnecessary Reordering:** Independent installations (e.g., `font_ready`, `screen_ready`) can be added but may introduce conflicts if not aligned with the task’s scope.  

**Observations:**  
- The task succeeded in producing `glyph_ready` (step 1) but failed later due to an irreversible failure during `install_print` (step 5).  
- The failure was attributed to a `missing_processing_prerequisite`, suggesting `print_ready` required unmet dependencies or incompatible co-installed components (e.g., `text_ready`, `screen_ready`).  
- The starting stock included `runtime_ready`, which may have been a hidden prerequisite for later steps, but its role in the failure is unconfirmed.  

**Unresolved Cases:**  
- **Untested Possibility:** The `print_ready` failure could stem from a dependency on an unstated component (e.g., `layout_ready` or `raster_ready`) or a conflict with `text_ready`.  
- **Evidence Rules Out:** Installing `glyph_ready` alone (without additional components) would not inherently cause failure, as it was successfully produced in step 1.  

**Preserved Alternatives:**  
- The task might have succeeded if `print_ready` was omitted, but this requires verifying if the original target (glyph_ready) was fully validated before the failed step.  
- The `runtime_ready` component’s role in the failure remains ambiguous, as it was already present in the starting stock.  

**Applicability:** This skill applies to workflows where the required output is singular and non-overlapping with optional components, ensuring minimal risk of dependency conflicts.
</trajectory_skill>

<trajectory_skill id="CU06-R07">


### Provisional Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules:**  
- **Dependency Order:** To achieve `layout_ready`, install prerequisite components (`runtime`, `glyph`, `font`, `text`) sequentially before installing `layout`. This sequence ensures all necessary outputs are available for the final step.  
- **Prerequisite Validation:** Each component installation must be completed without voiding the image (i.e., no redundant or missing prerequisites).  
- **Submission Trigger:** Once `layout_ready` is installed, submit the image immediately to avoid resource exhaustion or irreversible failures.  

**Observations Establish:**  
- The trajectory confirms that installing `layout` after `runtime`, `glyph`, `font`, and `text` leads to a successful submission.  
- The process score increases incrementally, suggesting each step contributes to the final outcome.  
- The `layout_ready` output is only available after all prior installations, implying dependencies not explicitly stated in the rules.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., skipping `text` or rearranging `font`/`glyph`) might still work, but this trajectory does not test them.  
- The necessity of all intermediate components for `layout` is inferred but not definitively proven.  

**Evidence Rules Out:**  
- Installing `layout` without prior components (e.g., skipping `runtime`) would void the image, as seen in the irreversible failure rule.  
- Submitting before `layout_ready` is achieved would fail, as the required output is not met.  

**Preserved Alternatives:**  
- The sequence may not be the only valid path; other orders could achieve `layout_ready` if dependencies are satisfied.  
- The exact nature of dependencies (e.g., why `text` precedes `layout`) remains unspecified, allowing for future refinement.  

This skill prioritizes sequential installation of inferred prerequisites, validated by the trajectory’s success, while acknowledging unresolved dependency details.
</trajectory_skill>

<trajectory_skill id="CU06-R08">


### Provisional Skill: **Preview Installation Prerequisites**

**Supported Rules:**  
- Installing the `preview_ready` component requires an unobserved prerequisite not fulfilled in this instance.  
- The failure to install `preview_ready` (step 6) confirms that missing prerequisites void the image, as the candidate was irreversibly failed.  
- Independent installations (e.g., `layout_ready`, `raster_ready`) do not inherently satisfy dependencies for `preview_ready`.  

**Observations:**  
- The trajectory installs `layout_ready` (step 4) and `raster_ready` (step 5) without triggering failures, but `preview_ready` (step 6) fails due to a prerequisite gap.  
- The starting stock included `runtime_ready`, but no other components listed in the `available_outputs` (e.g., `export_ready`, `print_ready`, `pdf_ready`) were installed before the failure.  

**Unresolved Cases:**  
- The specific prerequisite for `preview_ready` remains unidentified. It could involve a missing component (e.g., `export_ready` or `print_ready`) or an installation order dependency.  
- The failure does not rule out scenarios where `preview_ready` could succeed with additional components or in a different sequence.  

**Caveats:**  
- This instance does not establish a universal rule for `preview_ready` dependencies.  
- The failure could stem from an untested interaction between installed components (e.g., `layout_ready` and `raster_ready`) and `preview_ready`.  

**Actionable Insight:**  
When installing `preview_ready`, verify the presence of all unlisted prerequisites (e.g., `export_ready`, `print_ready`, or a hidden dependency) to avoid irreversible failures.
</trajectory_skill>

<trajectory_skill id="CU06-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness

**Supported Rules:**  
1. **Dependency Order:** Install components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`. This order ensures prerequisites are met before installing the final `pdf_ready` output.  
2. **Prerequisite Check:** Only install components that are explicitly required for the final output (`pdf_ready`), avoiding unnecessary steps.  
3. **Resource Management:** Each installation consumes one work unit; monitor remaining units to avoid premature exhaustion.  

**Observations:**  
- The trajectory successfully achieved `pdf_ready` by sequentially installing components, with each step adding a new output to `available_outputs`.  
- The order of installation aligns with the observed steps, suggesting dependencies where later components (e.g., `layout`, `pdf`) rely on earlier ones (e.g., `font`, `text`).  

**Unresolved Cases:**  
- **Alternative Order:** The evidence does not rule out other valid installation sequences if dependencies are met. For example, `runtime` might not strictly precede `glyph` in all scenarios.  
- **Implicit Dependencies:** The exact dependencies between components (e.g., why `layout` must come before `pdf`) are not explicitly stated in the context, leaving room for alternative explanations.  

**Caveats:**  
- A single successful trajectory does not confirm this order is universally optimal. Other sequences might work if dependencies are satisfied.  
- The skill assumes that all required components for `pdf_ready` are included in the installation steps, but missing components could invalidate the process.  

**Applicability:**  
Use this sequence when the target output is `pdf_ready` and the starting stock is empty. Adjust order if dependencies differ in other instances.
</trajectory_skill>

<trajectory_skill id="CU06-R10">


### Provisional Skill: Component Dependency Resolution for PDF Installation  
**Supported Rules**:  
1. **Prerequisite Check**: Install PDF requires all dependencies (e.g., layout, text, or other components) to be installed before attempting the PDF installation.  
2. **Order Sensitivity**: Installation order matters; missing intermediate components (e.g., layout or text) can void the PDF installation.  
3. **Reuse Readiness**: Reuse existing outputs (e.g., `runtime_ready` from starting stock) to avoid redundant steps.  

**Applicability**:  
- Valid for work orders requiring `pdf_ready` where `runtime_ready` is pre-installed.  
- Applicable when `install_pdf` fails due to unmet prerequisites, as observed in the trajectory.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact missing prerequisite for `pdf_ready` (e.g., `layout_ready`, `text_ready`, or `export_ready`) remains undetermined.  
- **Evidence Rules Out**: `runtime_ready` was already present, so it was not the missing component.  

**Observations**:  
- Installing `glyph_ready` and `font_ready` succeeded but did not satisfy `pdf_ready`'s dependencies.  
- The failed `install_pdf` attempt confirmed that prerequisites were unmet, ending the order.  

**Preserved Alternatives**:  
- The trajectory does not confirm whether `layout_ready` or other components were required, leaving room for alternative explanations.  
- Independent installations (e.g., `install_preview` or `install_raster`) might also influence dependency resolution but were not tested here.  

**Action Guidance**:  
Before attempting `install_pdf`, inspect available outputs to confirm all prerequisites (e.g., `layout_ready`, `text_ready`) are installed. Reorder steps if dependencies are missing.
</trajectory_skill>

<trajectory_skill id="CU06-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules:**  
- **Dependency Order:** To achieve `preview_ready`, components must be installed in the sequence: `runtime`, `glyph`, `font`, `screen`, then `preview`. This order ensures prerequisites are met before finalizing the target output.  
- **Single-Use Constraint:** Installing a component that is already ready or missing prerequisites voids the image, so steps must align with available_outputs and starting_stock.  
- **Resource Management:** Each installation consumes 1 work unit, requiring careful tracking of remaining calls and units.  

**Observations:**  
- The trajectory successfully installs `runtime`, `glyph`, `font`, `screen`, and `preview` in sequence, with each step adding a new output to `available_outputs`.  
- Submission succeeds only after all required components (including non-target ones like `runtime` and `screen`) are installed, implying hidden dependencies.  

**Unresolved Cases:**  
- **Alternative Paths:** The evidence does not rule out other installation orders (e.g., installing `screen` before `font`) if dependencies are explicitly defined elsewhere.  
- **Generalization:** This sequence works for this instance but may not apply universally; a single example cannot establish an "always" rule.  

**Caveats:**  
- The observed success relies on the specific order of installations, but the rules do not explicitly state why these components are prerequisites. Other trajectories might require different sequences.  
- The `submit_installation` tool is valid only when all requested outputs (including non-target components) are ready, as demonstrated here.
</trajectory_skill>

<trajectory_skill id="CU06-R12">


### Provisional Skill: Dependency Verification for Preview Installation  
**Supported Rules**:  
- **Prerequisite Check**: Before installing `preview_ready`, ensure all required components (e.g., `layout_ready`, `text_ready`, or others) are installed.  
- **Order Flexibility**: Independent installations may be reordered, but prerequisites must be fulfilled.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image, ending the order.  

**Observations**:  
- The trajectory failed at `install_preview` due to a `missing_processing_prerequisite` error, indicating a prerequisite was unmet.  
- Available outputs after installing `text_ready` included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but no explicit mention of `layout_ready` or other dependencies.  
- The starting stock included `runtime_ready`, but this alone was insufficient for `preview_ready`.  

**Unresolved Cases**:  
- The exact prerequisite for `preview_ready` is unspecified (e.g., could be `layout_ready`, `export_ready`, or another component).  
- The failure could stem from an untested dependency (e.g., `layout_ready`) or an implicit requirement not listed in the tools.  

**Alternative Explanations**:  
1. **Missing Prerequisite**: `preview_ready` requires a component not installed (e.g., `layout_ready`).  
2. **Order Dependency**: Even with `text_ready`, `preview_ready` might depend on a specific sequence (e.g., `layout` before `preview`).  
3. **Tool Limitation**: The `install_preview` tool may have an unlisted prerequisite (e.g., `raster_ready` or `pdf_ready`).  

**Actionable Insight**:  
Verify all dependencies for `preview_ready` via `inspect` before installation. This avoids voiding the image and ensures efficient use of work units.
</trajectory_skill>

<trajectory_skill id="CU06-R13">


### Provisional Skill: Print Installation Dependency Chain  
**Supported Rules:**  
- **Installation Order Flexibility:** Independent components (e.g., `runtime`, `font`, `text`, `layout`, `raster`) can be installed in any order, as per the "independent legal installations may be reordered" rule.  
- **Critical Final Step:** The `print_ready` output is achieved only after installing the `print` component, which is explicitly required by the task.  
- **Resource Management:** Each installation consumes one work unit, and the trajectory demonstrates that sufficient units (11 → 4) were available to complete the sequence.  

**Observations Establish:**  
- The `print_ready` output was successfully generated after installing the `print` component (Step 7), confirming its validity as a terminal step.  
- The trajectory’s success (accepted outcome) validates that the sequence of installations (runtime → glyph → font → text → layout → raster → print) meets the task’s requirements.  

**Untested Possibility:**  
- The order of installing non-`print` components (e.g., `runtime`, `font`, `text`) may not be strictly required. The evidence does not rule out alternative sequences (e.g., installing `print` first if prerequisites are met).  

**Evidence Rules Out:**  
- Installing `print` without prior components (e.g., skipping `layout` or `raster`) would violate the "single-use" rule, as missing prerequisites void the image. This case confirms that `print` was installed after necessary dependencies.  

**Alternative Explanations:**  
- The `print_ready` output might depend on implicit prerequisites (e.g., `layout` or `raster`), but the task’s rules do not explicitly define such dependencies. The trajectory’s success does not confirm or deny these.  
- The `submit_installation` step was valid because all required outputs (including `print_ready`) were present, aligning with the "submit when every requested output is ready" rule.  

This skill applies to workflows requiring `print_ready` as the final output, but dependencies for intermediate components remain open to reordering.
</trajectory_skill>

<trajectory_skill id="CU06-R14">


### Skill: Print Installation Prerequisite Dependency  
**Supported Rules**:  
- **Install Print requires Layout** (or another prerequisite not explicitly listed in the trajectory).  
- **Missing prerequisites void the installation** (confirmed by the failed attempt).  
- **Independent installations may be reordered** (e.g., Layout could be installed before Print).  

**Observations**:  
- The trajectory failed at `install_print` due to a **missing processing prerequisite**, indicating the Print component depends on an uninstalled prerequisite (likely **layout_ready**, as it was not in `available_outputs`).  
- **Font, Glyph, Text, and Screen** were installed successfully, but **Layout** was absent.  
- **Runtime** was present from `starting_stock`, but it is not explicitly tied to Print.  

**Unresolved Cases**:  
- The exact prerequisite for Print is **untested** (could be Layout, PDF, Export, or another component).  
- The failure could also stem from **work unit exhaustion** (6 units remaining after the failed step), though the error explicitly cited a prerequisite issue.  

**Alternative Explanations**:  
- The Print component might depend on **PDF** or **Raster** (not installed).  
- The failure could be due to an **unlisted dependency** (e.g., a hidden system requirement).  

**Applicability**:  
- This rule applies when **Print is the target output** and **Layout (or another prerequisite) is missing**.  
- It does **not** establish a universal rule (e.g., Print may require different prerequisites in other contexts).  

**Action Guidance**:  
- Always inspect `available_outputs` before installing Print.  
- Prioritize installing **Layout** (or other untested prerequisites) if Print fails.
</trajectory_skill>

<trajectory_skill id="CU06-R15">


### Provisional Skill: Sequential Component Installation for Raster Readiness  
**Supported Rules:**  
1. **Dependency Chain:** To achieve `raster_ready`, components must be installed in a specific order: `runtime`, `glyph`, `font`, `text`, `layout`, and finally `raster`. This sequence ensures prerequisites are met for each subsequent installation.  
2. **Single-Use Installation:** Installing a component that is already ready or with missing prerequisites voids the image, so each step must validate the current state of `available_outputs`.  
3. **Submission Condition:** All required outputs (e.g., `raster_ready`) must be present before submitting.  

**Observations Established:**  
- The trajectory successfully installs components sequentially, with each step adding a new output to `available_outputs`.  
- The final submission accepted the image only after `raster_ready` was installed, confirming it as the required output.  
- No irreversible failures occurred, indicating the sequence adhered to installation rules.  

**Untested Possibilities:**  
- Alternative orders (e.g., installing `layout` before `text`) might still work if dependencies are satisfied, but this case does not confirm or refute such possibilities.  
- The necessity of `runtime` as a foundational component remains untested in other contexts.  

**Ruled-Out Cases:**  
- Installing `raster` before its dependencies (e.g., `layout`, `text`) would void the image, as evidenced by the irreversible failure rule.  
- Skipping intermediate components (e.g., omitting `font`) would prevent `text_ready` from being produced, blocking `layout` and `raster` installation.  

**Alternative Explanations:**  
- The success of this sequence could depend on hidden dependencies (e.g., `runtime` enabling other tools).  
- The order might not be strictly required in all cases, but this example demonstrates a valid path.  

This skill emphasizes dependency adherence but acknowledges that other valid sequences may exist depending on unobserved rules.
</trajectory_skill>

<trajectory_skill id="CU06-R16">


### Provisional Skill: Raster Dependency Precedence  
**Supported Rules**:  
- **Raster Installation Requirement**: The installation of components like `print` depends on `raster_ready` being available. Installing `print` without `raster_ready` triggers a prerequisite failure, voiding the image.  
- **Required Output Priority**: The task's target (`raster_ready`) must be installed before dependent components (e.g., `print`) to avoid irreparable failures.  

**Observations Established**:  
- The trajectory failed due to a missing prerequisite when installing `print`, which the evidence implicates as requiring `raster_ready`.  
- `raster_ready` was never installed, despite being the required output, indicating a critical dependency gap.  

**Untested Possibility**:  
- Other components (e.g., `layout`, `text`) might also depend on `raster_ready`, but this is unconfirmed. The evidence only rules out installing `print` without `raster_ready`.  

**Alternative Explanations**:  
- The failure could stem from an unobserved dependency chain (e.g., `print` requiring `layout` or `text` in addition to `raster`).  
- The order of installation might matter for unrelated components, but the data does not clarify this.  

**Applicability**: This skill applies to work orders where dependent components (e.g., `print`, `preview`, `export`) require `raster_ready`. Always verify prerequisite availability before installing such components.  

**Note**: A single failure does not confirm an "always" rule. Further testing is needed to validate dependencies across all components.
</trajectory_skill>

<trajectory_skill id="CU06-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness

**Supported Rules:**  
1. **Dependency Order:** Install `runtime`, `glyph`, `font`, and `screen` components in sequence to achieve `screen_ready`. This order ensures prerequisites are met before installing the final component.  
2. **Submission Condition:** Submit the installation only after all required outputs (`screen_ready`) are explicitly listed in `available_outputs`.  

**Applicability:**  
- Valid for work orders requiring `screen_ready` as the sole output, with no pre-existing components in `starting_stock`.  
- Assumes components are supplier-locked and must be installed in the specified order to avoid voiding the image.  

**Unresolved Cases:**  
- **Alternative Dependencies:** The example does not confirm whether `runtime`, `glyph`, or `font` are strictly required for `screen_ready`. Other component combinations might suffice, but this is untested.  
- **Reordering Validity:** The trajectory installs components sequentially, but independent installations (e.g., `screen` first) could theoretically work. This is not ruled out by the evidence.  

**Observations:**  
- The trajectory successfully installs `runtime`, `glyph`, `font`, and `screen` in sequence, with each step adding a new output to `available_outputs`.  
- Submission occurs after `screen_ready` is explicitly listed, confirming the required output is met.  

**Note:** This skill is derived from a single successful example and does not establish universal rules. Other workflows or dependencies may exist but are not validated here.
</trajectory_skill>

<trajectory_skill id="CU06-R18">


### Provisional Skill: Component Installation Prerequisites and Task Completion

**Supported Rules:**  
1. **Prerequisite Dependency:** Installing a component requires that all prerequisite components are already installed. For example, installing `pdf_ready` may depend on components like `layout_ready` or `font_ready`, which were not verified in this case.  
2. **Single-Use Installation:** Installing a component that is already available or lacks prerequisites voids the image and ends the task. This was observed when `install_pdf` failed due to a missing prerequisite.  
3. **Independent Legal Installations:** Components like `screen_ready` can be installed independently if their prerequisites are met. However, this trajectory does not test whether `screen_ready` could have been installed successfully.  

**Applicability:**  
- **Rules 1 and 2** apply universally to all components, as evidenced by the failure of `install_pdf` (step 4).  
- **Rule 3** is untested here, as the trajectory does not attempt to install `screen_ready` (the required output).  

**Unresolved Cases:**  
- **Untested Possibility:** Installing `screen_ready` directly might have succeeded if prerequisites (e.g., `runtime_ready`, `layout_ready`, or others) were already met. However, the trajectory does not attempt this, so it cannot confirm or rule out success.  
- **Evidence Rules Out:** Attempting to install `pdf_ready` without verifying its prerequisites (e.g., missing components like `layout_ready`) leads to task failure, as seen in step 4.  

**Alternative Explanations:**  
- The failure could stem from an unlisted prerequisite for `pdf_ready` (e.g., a component not mentioned in the tools).  
- The task might have succeeded if `screen_ready` was installed instead of `pdf_ready`, but this remains untested.  

**Conclusion:**  
The trajectory demonstrates that prerequisite checks are critical. While `install_pdf` failed due to missing dependencies, the success of `screen_ready` remains unverified. Future tasks should prioritize installing required components (e.g., `screen_ready`) directly if prerequisites are confirmed, avoiding actions with untested dependencies.
</trajectory_skill>

<trajectory_skill id="CU06-R19">


### Provisional Skill: Text Installation Dependency Sequence  
**Supported Rules:**  
- **Install dependencies before the target component**: The trajectory shows `font_ready`, `glyph_ready`, and `runtime_ready` were installed prior to `text_ready`, which aligns with the observed success. This suggests a potential dependency chain where `text_ready` requires prior installation of `font`, `glyph`, and `runtime`.  
- **Independent installations may be reordered**: The tools allow reordering independent steps (e.g., `install_runtime` first, then `install_glyph`), but the trajectory’s sequence worked. This implies that while reordering is permissible, the observed sequence is valid for this case.  

**Observations Establish:**  
- The successful delivery of `text_ready` required the prior installation of `font_ready`, `glyph_ready`, and `runtime_ready` (as these were available before the final step).  
- The use of `submit_installation` after all required outputs were present (including `text_ready`) confirmed the task’s completion.  

**Untested Possibility vs. Ruled Out Cases:**  
- **Untested possibility**: Could `text_ready` be installed without `font_ready` or `glyph_ready`? The evidence does not rule this out, as the trajectory’s success does not confirm or deny such a scenario.  
- **Ruled out**: Installing `text_ready` before `font_ready` or `glyph_ready` would violate the observed sequence, but this is not definitively proven by the data (as the task’s success could still be coincidental).  

**Alternative Explanations Preserved:**  
- The sequence might reflect a strict dependency chain (e.g., `text_ready` requires `font` and `glyph` for functionality).  
- The order could be arbitrary, with the success attributed to the correct components being installed regardless of sequence.  
- Resource constraints (e.g., work units) might have influenced the order, though the trajectory shows sufficient units remaining.  

**Applicability:** This skill applies to workflows requiring `text_ready` as a target output, but it does not generalize to all cases (e.g., other components or workflows).
</trajectory_skill>

<trajectory_skill id="CU06-R20">


### Skill: Text Installation Dependency Chain  
**Supported Rules**:  
- To achieve `text_ready`, the components `glyph_ready` and `font_ready` must be installed first.  
- Installing `text` requires prior installation of `glyph` and `font` to avoid voiding the image.  
- Independent installations (e.g., `raster`) are optional but may trigger irreversible failures if attempted after prerequisites are missing.  

**Applicability**:  
This rule applies when the target output is `text_ready` and the starting stock includes `runtime_ready`. The sequence `install_glyph → install_font → install_text` ensures the required outputs are met without voiding the image.  

**Unresolved Cases**:  
- The failure during `install_raster` suggests that installing non-target components may depend on unstated prerequisites (e.g., `raster` might require `layout` or `preview`).  
- The evidence does not confirm whether `text_ready` could be achieved without `glyph_ready` or `font_ready`, as the task succeeded before the failure.  

**Preserved Alternatives**:  
- `text_ready` might require additional components (e.g., `layout` or `pdf`) in other contexts.  
- The failure during `install_raster` could stem from resource limits (e.g., work units) rather than missing prerequisites.
</trajectory_skill>