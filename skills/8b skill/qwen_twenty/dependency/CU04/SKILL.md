<trajectory_skill id="CU04-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness

**Supported Rules:**  
1. **Prerequisite Chain:** Install components in an order that progressively builds required dependencies (e.g., `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`). This sequence ensures all intermediate outputs are available for subsequent installations.  
2. **Independent Reordering:** While the example follows a specific order, the rules allow reordering independent installations. However, the trajectory suggests that installing `export` last is critical to avoid voiding the image.  
3. **Completion Threshold:** Submit only after all required outputs (e.g., `export_ready`) are explicitly produced.  

**Applicability:**  
- Valid for workflows requiring `export_ready` as the final output.  
- Assumes components like `runtime`, `glyph`, and `font` are prerequisites for higher-level components (e.g., `text`, `layout`, `pdf`).  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The trajectory does not explicitly state dependencies between components (e.g., does `layout` require `text`?). Alternative explanations suggest some components may be functionally interdependent, but this is untested.  
- **Redundancy Risk:** Installing non-essential components (e.g., `pdf`) may not be strictly required for `export_ready`, but the example includes them. This could be a valid path or an artifact of the starting state.  

**Evidence Rules Out:**  
- Installing `export` before all prerequisites (e.g., `layout`, `pdf`) would void the image.  
- Submitting prematurely (before `export_ready`) would fail.  

**Alternative Explanations:**  
- The sequence might prioritize resource efficiency (e.g., using `work_units` optimally).  
- Some components (e.g., `raster`, `preview`) could be optional, but the example excludes them.  

**Key Takeaway:**  
The trajectory demonstrates that installing components in a logical sequence (starting with foundational ones like `runtime`) ensures success, but the exact order remains flexible as long as dependencies are met.
</trajectory_skill>

<trajectory_skill id="CU04-R02">


### Provisional Skill: Export Installation Dependency  
**Supported Rules**:  
- `install_export` requires `layout_ready` as a prerequisite.  
- Installing `export_ready` without fulfilling its dependencies (e.g., `layout_ready`) results in a `missing_processing_prerequisite` failure.  

**Applicability**:  
- This rule applies when `install_export` is attempted in a context where `layout_ready` is not yet installed.  
- The observed failure in the trajectory confirms that `layout_ready` was absent when `install_export` was executed.  

**Unresolved Cases**:  
- The evidence does not explicitly confirm whether `layout_ready` is the sole prerequisite for `install_export` or if other components (e.g., `font_ready`, `text_ready`) are also required.  
- Alternative explanations (e.g., insufficient work units, incorrect tool ordering) are not ruled out but are less likely given the direct failure message.  

**Preserved Alternatives**:  
- The failure could stem from an untested dependency chain (e.g., `layout_ready` depends on another component).  
- The `missing_processing_prerequisite` error might relate to a different component (e.g., `pdf_ready`) not accounted for in the observed steps.  

**Actionable Guidance**:  
- Always verify `layout_ready` is installed before invoking `install_export`.  
- Use `inspect` to confirm available outputs before attempting critical installations.
</trajectory_skill>

<trajectory_skill id="CU04-R03">


### Provisional Skill: Font Installation Dependency Sequence  
**Supported Rules:**  
1. **Prerequisite Installation:** To achieve `font_ready`, install `runtime_ready` and `glyph_ready` before `font_ready`.  
2. **Order Sensitivity:** Install components in the sequence `runtime → glyph → font` to avoid voiding the image.  
3. **Minimal Installation:** Only install components explicitly required for the target output (`font_ready`), reusing supplied outputs where possible.  

**Observations Establish:**  
- The trajectory successfully installs `runtime`, `glyph`, and `font` in sequence, producing `font_ready` and completing the task.  
- Installing `runtime` and `glyph` first avoids voiding the image, implying they are prerequisites for `font`.  
- The final submission confirms acceptance of the image with all required outputs.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., `glyph → runtime → font`) might also work if dependencies are met.  
- Other components (e.g., `preview`, `layout`) could be installed independently without affecting the Font task.  

**Resolved Cases:**  
- Installing `font` without `runtime` or `glyph` would void the image (evidence rules this out).  
- A single example (this trajectory) does not confirm an "always" rule, but the observed sequence is valid.  

**Preserved Alternatives:**  
- Dependencies might be implicit (e.g., `font` requires `glyph` for rendering, `runtime` for execution).  
- Work unit constraints or resource availability could alter the optimal sequence.
</trajectory_skill>

<trajectory_skill id="CU04-R04">


### Provisional Skill: Font Installation Dependency  
**Supported Rules:**  
- **Font Installation Prerequisite:** The `install_font` tool requires prior installation of `glyph_ready` and `runtime_ready` to succeed. This is inferred from the trajectory where `install_font` completed successfully after `install_glyph` and `runtime_ready` were available.  
- **Independent Installations:** Components like `text_ready` can be installed independently once prerequisites are met, as `install_text` succeeded without conflicts.  

**Applicability:**  
- Valid for work orders requiring `font_ready` where `glyph_ready` and `runtime_ready` are present in starting_stock or installed beforehand.  
- Applicable when the target output is explicitly `font_ready`, and other components (e.g., `text_ready`) are optional.  

**Unresolved Cases:**  
- **PDF Installation Failure:** The attempt to install `pdf_ready` failed due to a missing prerequisite, but the exact dependency (e.g., `layout_ready` or `raster_ready`) is untested. The evidence does not specify which component was missing, leaving alternative explanations (e.g., unmet dependencies, resource exhaustion).  
- **Work Unit Constraints:** The trajectory consumed 3 work units (initial 11 → 8 remaining), but the failure occurred after 4 steps. This does not establish a general rule about work unit thresholds for PDF installation.  

**Caveats:**  
- A single instance cannot confirm whether `pdf_ready` requires additional components beyond those listed.  
- The success of `install_font` does not guarantee it will always succeed in other contexts without verifying prerequisite availability.  

**Observations:**  
- `install_font` completed successfully after `install_glyph` and `runtime_ready` were installed.  
- `install_pdf` failed with a "missing_processing_prerequisite" error, but the specific missing component remains undetermined.
</trajectory_skill>

<trajectory_skill id="CU04-R05">


### Provisional Skill: Direct Installation of Required Component  

**Supported Rules:**  
- **Install the required component directly** when its installation is unambiguous and does not depend on other components. This minimizes steps and avoids unnecessary prerequisites.  
- **Independent installations may be reordered** if they do not conflict, but prioritize the required output to ensure task completion.  
- **Avoid installing components already ready** to prevent voiding the image.  

**Applicability:**  
This skill applies when the required output (e.g., `glyph_ready`) is explicitly stated, and no explicit dependencies exist between components. It assumes that the required component can be installed without prerequisites, as seen in the trajectory where `install_glyph` succeeded after `install_runtime` (even though `runtime_ready` was not a prerequisite for `glyph_ready`).  

**Unresolved Cases:**  
- **Untested possibility:** Could `install_runtime` have been skipped entirely, with `install_glyph` installed directly? The evidence does not rule this out, as the trajectory’s success does not confirm or deny this alternative.  
- **Evidence rules out:** Installing redundant components (e.g., `runtime_ready`) when the required output is already achievable without them.  

**Preserved Alternatives:**  
- The trajectory’s success may depend on the order of installation, even if dependencies are not explicitly stated.  
- The `runtime_ready` output might indirectly enable `glyph_ready` (e.g., through resource allocation), though this is not confirmed by the observations.  

**Observations:**  
- `install_glyph` produced `glyph_ready` successfully, fulfilling the target output.  
- `install_runtime` was installed first, but its necessity is unverified.  
- Submission succeeded after installing only the required component (`glyph_ready`), suggesting that the order of installation is not strictly required.  

**Conclusion:**  
The trajectory demonstrates that the required component (`glyph_ready`) can be installed directly to complete the task. While other components (e.g., `runtime_ready`) may be installed, their necessity remains unproven. This skill prioritizes the required output and avoids unnecessary steps, but alternative explanations for the observed success are preserved.
</trajectory_skill>

<trajectory_skill id="CU04-R06">


### Provisional Skill: Glyph Installation Dependency  
**Supported Rule**: Installing the `glyph_ready` component requires the presence of `runtime_ready` (already supplied in starting_stock). This was confirmed by the successful installation of `glyph_ready` in step 1 without additional prerequisites.  
**Applicability**: Valid when `runtime_ready` is present and no conflicting components are installed afterward.  
**Unresolved Case**: The failure in step 5 (installing `print_ready`) may depend on unstated prerequisites (e.g., `layout_ready` or `export_ready`), but this does not invalidate the glyph installation.  
**Evidence Rules Out**: The glyph installation itself was not the cause of the task failure.  
**Alternative Explanation**: The Print failure could stem from a separate unmet dependency, unrelated to the Glyph installation sequence.
</trajectory_skill>

<trajectory_skill id="CU04-R07">


### Provisional Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules**:  
1. **Component Dependencies**: Install `runtime`, `glyph`, `font`, `text`, and `layout` in sequence to achieve `layout_ready`. Each step builds on prior installations, with no explicit prerequisites defined in the context.  
2. **Resource Management**: Each installation consumes one work unit, reducing the remaining budget. The trajectory used 5 work units (initial 11 → final 6).  
3. **Submission Condition**: All required outputs (`layout_ready`) must be available before submitting. The trajectory confirmed this by submitting after `layout_ready` was added.  

**Applicability**:  
- Valid for work orders requiring `layout_ready` as the sole output.  
- Assumes no dependencies between components (e.g., `layout` does not require `export` or `preview`).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out other installation sequences (e.g., `font` before `glyph`). The context allows reordering independent installations, so this trajectory’s sequence is one of multiple possibilities.  
- **Missing Prerequisites**: If a component requires another (e.g., `layout` depends on `text`), the observed sequence would fail. However, the trajectory’s success suggests such dependencies are not enforced here.  

**Evidence Rules Out**:  
- Installing `layout` before `text` or other components would void the image (per "installation with a missing prerequisite permanently voids the only image"). The trajectory avoided this by installing `layout` last.  

**Preserved Alternatives**:  
- Other component orders (e.g., `install_print` before `install_text`) might work if they align with hidden dependencies.  
- The trajectory’s success does not confirm or deny the necessity of intermediate steps like `install_export` or `install_preview`.
</trajectory_skill>

<trajectory_skill id="CU04-R08">


### Provisional Skill: Layout Installation Dependency Chain and Export Prerequisite Failure  

**Supported Rules:**  
1. **Component Installation Order:** Install components in a sequence that builds prerequisites incrementally (e.g., `glyph`, `font`, `text`, `layout`) to avoid voiding the image.  
2. **Independent Installations:** Components like `screen` or `export` can be installed independently if their prerequisites are met, but their installation may depend on unseen constraints.  
3. **Prerequisite Enforcement:** Installing `export` requires an unobserved prerequisite (not listed in `available_outputs` or `starting_stock`), which was missing in this case.  

**Observations:**  
- The trajectory successfully installed `layout_ready` (step 4) by reusing `runtime_ready` from `starting_stock` and sequentially installing `glyph`, `font`, and `text`.  
- `export_ready` failed at step 6 due to a **missing_processing_prerequisite**, indicating an unmet requirement not explicitly documented in the tool descriptions.  

**Unresolved Cases:**  
- The exact prerequisite for `export` remains unidentified (e.g., a missing component like `raster` or `preview`).  
- The failure does not invalidate earlier steps, as the image was not permanently voided until the final attempt.  

**Alternative Explanations:**  
- The prerequisite might be a hidden dependency (e.g., a system-level resource or a component not listed in the toolset).  
- The failure could stem from a work unit exhaustion (only 5 units remained), though the error explicitly cites a prerequisite issue.  

**Applicability:**  
This skill applies to workflows requiring `layout_ready` but warns against assuming `export` can be installed without verifying unlisted prerequisites.
</trajectory_skill>

<trajectory_skill id="CU04-R09">


### Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules**:  
1. **Dependency Chain**: Install components in the order `Runtime → Glyph → Font → Text → Layout → PDF` to ensure all prerequisites for `pdf_ready` are met. This sequence aligns with the observed trajectory where each step added a required output without voiding the image.  
2. **Prerequisite Enforcement**: Installing a component with missing prerequisites (e.g., installing `pdf_ready` before `layout_ready`) permanently voids the image. Thus, all components listed in the trajectory must be installed before submission.  
3. **Independent Reordering**: While the observed sequence worked, independent installations may be reordered if dependencies are satisfied (e.g., `Runtime` is a foundational component, but others like `Font` or `Text` might be optional).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out other valid sequences (e.g., installing `Font` before `Glyph` if no dependency exists between them).  
- **Work Unit Constraints**: The trajectory used 6 work units (initial 11 → final 5). A different order might require more or fewer units if steps with higher costs are prioritized.  

**Observations**:  
- The trajectory successfully installed all components required for `pdf_ready` without voiding the image.  
- The final submission was accepted, confirming the sequence met the target.  
- No irreversible failures occurred, preserving the image until submission.  

**Caveats**:  
- A single successful trajectory does not confirm this order is universally optimal.  
- Missing components (e.g., skipping `Layout`) would invalidate the image, but the evidence does not test this scenario.
</trajectory_skill>

<trajectory_skill id="CU04-R10">


### Provisional Skill: PDF Installation Prerequisites  
**Supported Rules:**  
1. **Dependency Check:** Installing `pdf_ready` requires verifying the presence of prerequisite components (e.g., `layout_ready`, `text_ready`, or others not explicitly listed in the tool's description).  
2. **Prerequisite Failure:** The observed failure in `install_pdf` (due to `missing_processing_prerequisite`) rules out the possibility of installing PDF without fulfilling its dependencies.  
3. **Order of Operations:** Independent installations (e.g., `install_glyph`, `install_screen`) may be reordered, but critical dependencies must be resolved before attempting PDF installation.  

**Unresolved Cases:**  
- The exact prerequisites for `pdf_ready` are not explicitly defined in the tool's description, leaving ambiguity about which components must be installed first.  
- The failure could stem from unobserved dependencies (e.g., `layout_ready` or `text_ready`) not included in the available outputs (`glyph_ready`, `runtime_ready`, `screen_ready`).  

**Alternative Explanations:**  
- The `pdf_ready` installation might require a prerequisite not listed in the available outputs (e.g., `layout_ready` or `text_ready`).  
- The failure could be due to a system-wide constraint (e.g., insufficient work units) rather than missing components, though the error message explicitly attributes it to a prerequisite issue.  

**Applicability:** This skill applies to workflows requiring `pdf_ready` where dependencies must be explicitly validated before installation. Single examples cannot confirm universal rules, but this trajectory establishes that prerequisites are critical.
</trajectory_skill>

<trajectory_skill id="CU04-R11">


### Provisional Skill: Preview Installation Sequence  
**Supported Rules:**  
- To achieve `preview_ready`, install `runtime_ready`, `glyph_ready`, `screen_ready`, and `preview_ready` in sequence, followed by `submit_installation`.  
- Each installation step must be executed only once, as repeated installations void the image.  
- The required output (`preview_ready`) is finalized after installing all prerequisite components (observed in the trajectory).  

**Observations Establish:**  
- The trajectory successfully delivers `preview_ready` by installing `runtime`, `glyph`, `screen`, and `preview` in order, with no irreversible failures.  
- The submission is accepted, confirming the sequence meets the target.  

**Unresolved Cases:**  
- **Alternative Dependencies:** The evidence does not confirm whether `runtime`, `glyph`, or `screen` are prerequisites for `preview`. The observed sequence may reflect a valid dependency chain or coincidental order.  
- **Redundant Installations:** Installing non-`preview` components (e.g., `runtime`, `glyph`) may not be strictly necessary for `preview_ready`, but the trajectory includes them. Other sequences might achieve the goal with fewer steps.  
- **Work Unit Constraints:** The example uses 4 installation steps and 1 submission, costing 5 calls. Alternative paths with fewer steps (e.g., skipping non-essential components) could exist but are untested.  

**Untested Possibility:**  
- A direct installation of `preview_ready` without intermediate components might work, but the trajectory does not test this.  

**Evidence Rules Out:**  
- Installing `preview_ready` before `runtime`, `glyph`, or `screen` would void the image (per the "single-use" rule).  
- Reinstalling a component (e.g., `runtime`) after it is already ready would end the order.  

**Note:** This skill applies to the observed instance but cannot generalize to all cases. Alternative sequences or dependencies may exist.
</trajectory_skill>

<trajectory_skill id="CU04-R12">


### Skill: Preview Installation Prerequisites  
**Supported Rules**:  
- **Dependency Check**: Installing `preview_ready` requires all listed prerequisites (e.g., `layout_ready`, `text_ready`, or others) to be installed and available.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image, ending the order.  
- **Resource Management**: Each installation consumes work units; ensure sufficient units before attempting critical steps.  

**Applicability**:  
- This rule applies when the target output is `preview_ready` and the available outputs include components like `text_ready`, `font_ready`, or `glyph_ready` but not `preview_ready`.  
- It is relevant when the `install_preview` tool fails due to a `missing_processing_prerequisite` error.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisite for `preview_ready` (e.g., `layout_ready`, `export_ready`, or another component) is not confirmed. The evidence only shows that `text_ready` and `runtime_ready` were present but insufficient.  
- **Alternative Explanation**: The failure could stem from a missing dependency not listed in the available outputs (e.g., a non-mentioned component or a version mismatch).  

**Observations**:  
- The trajectory shows `install_preview` failed after installing `text_ready`, `font_ready`, and `glyph_ready`, indicating these alone are insufficient.  
- The `runtime_ready` component (from starting stock) was present but did not resolve the prerequisite gap.  

**Action Guidance**:  
- Inspect available outputs (`inspect`) before installing `preview_ready` to confirm all required dependencies are met.  
- Avoid installing `preview_ready` without verifying its prerequisites, as this risks voiding the image.  

**Note**: This skill does not establish a universal rule for all cases. The failure in this instance may involve unobserved dependencies or system-specific constraints.
</trajectory_skill>

<trajectory_skill id="CU04-R13">


### Provisional Skill: Print Installation Sequence

**Supported Rules:**  
1. **Required Output Priority:** The `print_ready` component must be installed to satisfy the task's required output.  
2. **Independent Installations:** Components not directly dependent on `print_ready` (e.g., `font_ready`, `layout_ready`, etc.) can be installed in any order, as long as their prerequisites are met.  
3. **Prerequisite Check:** The `runtime_ready` component (already present in starting_stock) is a prerequisite for `print_ready`, ensuring compatibility.  

**Observations:**  
- The trajectory successfully installs `print_ready` as the final step, confirming its necessity for task completion.  
- Other components (e.g., `glyph_ready`, `text_ready`, `pdf_ready`) were installed sequentially but are not explicitly tied to `print_ready`'s dependency chain.  
- The order of non-critical components does not affect task success, aligning with the rule that independent installations may be reordered.  

**Unresolved Cases:**  
- **Alternative Dependencies:** It is untested whether `print_ready` requires specific other components (e.g., `layout_ready` or `text_ready`) to be installed first. The evidence does not confirm or deny this.  
- **Prerequisite Overlaps:** While `runtime_ready` is present, the trajectory does not explicitly verify if it is a strict prerequisite for `print_ready`, leaving room for alternative explanations.  

**Conclusion:**  
The trajectory demonstrates that installing `print_ready` is sufficient for task completion, but the exact dependency relationships for other components remain undetermined. The skill emphasizes the necessity of the required output while acknowledging the flexibility of non-critical installation sequences.
</trajectory_skill>

<trajectory_skill id="CU04-R14">


### Provisional Skill: Print Installation Prerequisites  
**Supported Rules**:  
- **Dependency Rule**: Installing `print_ready` requires the installation of `raster_ready` (untested possibility).  
- **Prerequisite Rule**: Missing components in the workflow (e.g., `raster_ready`) cause irreversible failure during `install_print`.  

**Observations**:  
- The trajectory failed at `install_print` with a `missing_processing_prerequisite` error.  
- Prior steps installed `screen_ready`, `text_ready`, `layout_ready`, and `preview_ready`, but `raster_ready` was not installed.  
- The starting stock included `font_ready`, `glyph_ready`, and `runtime_ready`, but `raster_ready` was absent.  

**Unresolved Cases**:  
- The failure could be due to an untested dependency (e.g., `raster_ready` required for `print_ready`).  
- Alternative explanations include missing dependencies not explicitly listed (e.g., `export_ready`, `pdf_ready`, or other components).  

**Key Distinction**:  
- **Untested Possibility**: `print_ready` requires `raster_ready` (not confirmed by evidence).  
- **Evidence Rules Out**: The failure was not caused by the absence of `font_ready`, `glyph_ready`, or `runtime_ready` (already present in starting stock).  

**Recommendation**: Future workflows must verify all dependencies for `print_ready` (e.g., `raster_ready`) before attempting installation.
</trajectory_skill>

<trajectory_skill id="CU04-R15">


### Provisional Skill: Sequential Component Installation for Raster Readiness  
**Supported Rules:**  
1. **Prerequisite Chain:** Install components in an order that progressively builds required outputs, ensuring each step's output is available before proceeding. For example, installing `runtime_ready` first may enable subsequent installations (e.g., `glyph_ready`, `font_ready`, etc.) as prerequisites for later components.  
2. **Minimal Installation:** Only install components necessary for the required output (`raster_ready`). Avoid redundant steps unless dependencies explicitly require them.  
3. **Submission Timing:** Submit the work order only after all required outputs (including `raster_ready`) are present in `available_outputs`.  

**Applicability:**  
- Valid for work orders requiring a single output (e.g., `raster_ready`) where dependencies are implicitly satisfied by installing intermediate components.  
- Assumes that installation order is flexible but sequential steps (as observed) align with hidden dependencies.  

**Unresolved Cases:**  
- **Alternative Order:** The evidence does not rule out installing `raster_ready` earlier if dependencies (e.g., `layout_ready`, `pdf_ready`) are already present.  
- **Unnecessary Steps:** The trajectory includes installations (e.g., `font_ready`, `text_ready`) not directly tied to `raster_ready`. These may be artifacts of the environment or untested possibilities.  

**Observations:**  
- The trajectory successfully achieves `raster_ready` by installing components in a specific sequence, but no explicit dependency rules are stated.  
- Submission succeeds only after all installed components (including non-essential ones) are available, suggesting that the system may implicitly require a complete set of outputs.  

**Caveats:**  
- A single example cannot confirm that this sequence is the only valid path.  
- The observed success may depend on unverified assumptions about component interdependencies.
</trajectory_skill>

<trajectory_skill id="CU04-R16">


### Skill: Raster Installation Dependency Verification  
**Supported Rules**:  
1. **Prerequisite Dependency**: Installing `raster_ready` requires prior installation of specific components, as evidenced by the failure in `CU04-R16` when `install_raster` was attempted without meeting the prerequisite.  
2. **Single-Use Constraint**: Installing a component that is already ready or lacks prerequisites voids the image, ending the order. This rules out reusing incomplete states for subsequent installations.  
3. **Order of Operations**: Components like `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` were installed before `raster_ready`, suggesting they may be indirect prerequisites, though this is not definitively confirmed.  

**Unresolved Cases**:  
- The exact prerequisites for `raster_ready` are not explicitly stated in the trajectory. While the failure in `CU04-R16` indicates a missing prerequisite, the specific component(s) required remain untested and unspecified.  
- The role of `runtime_ready` (already present in starting_stock) in enabling `raster_ready` is unverified.  

**Applicability**: This skill applies to work orders requiring `raster_ready`, emphasizing the need to verify prerequisites (e.g., `glyph`, `font`, `text`, or `layout` components) before attempting installation.  

**Alternative Explanations**:  
- The failure in `CU04-R16` could stem from a missing component not listed in the trajectory (e.g., `preview_ready` or `print_ready`).  
- The presence of `runtime_ready` might implicitly satisfy a prerequisite, but this is not confirmed by the evidence.  

**Caveat**: A single failure does not establish an absolute rule. Prerequisite dependencies must be validated per instance.
</trajectory_skill>

<trajectory_skill id="CU04-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules:**  
1. **Dependency Chain:** To achieve `screen_ready`, install `runtime_ready` and `glyph_ready` before `screen_ready`. This sequence aligns with observed process score progression (0.25 → 0.5 → 0.75 → 1.0), suggesting incremental validation of prerequisites.  
2. **Independent Reordering:** While the trajectory installs `runtime`, `glyph`, and `screen` in a specific order, the common instructions permit reordering independent installations. However, this case demonstrates a functional sequence where dependencies (if implied) are satisfied.  
3. **Submission Trigger:** Once all required outputs (`screen_ready`) are installed, use `submit_installation` to finalize the task.  

**Observations:**  
- The trajectory successfully installs `runtime`, `glyph`, and `screen` without voiding the image, confirming their compatibility as standalone components.  
- The starting stock had no pre-installed components, so all installations were necessary.  
- The process scores increase with each step, implying that each installation contributes to the final acceptance.  

**Unresolved Cases:**  
- **Dependency Assumption:** The evidence does not explicitly state that `runtime` or `glyph` are prerequisites for `screen`. This sequence may coincidentally work, or `screen` might require implicit dependencies not documented in the tool descriptions.  
- **Alternative Paths:** Other component combinations (e.g., `font`, `layout`, `text`) could theoretically fulfill the task, but this example does not test those possibilities.  

**Caveats:**  
- A single successful trajectory cannot confirm that `runtime` and `glyph` are always required. Future tasks may require different combinations.  
- The rule "install dependencies before the target component" is provisional and applies only if implicit dependencies exist, which are not explicitly defined in the context.
</trajectory_skill>

<trajectory_skill id="CU04-R18">


### Skill: Screen Installation Dependency  
**Supported Rules**:  
- **Screen Installation Prerequisites**: The `install_screen` tool requires `runtime_ready` (already present in starting_stock) and `glyph_ready` (installed in step 1). These components must be available before attempting `install_screen`.  
- **Independent Legal Installations**: Once prerequisites are met, `install_screen` can be executed independently of other components (e.g., `pdf_ready` is unrelated to the task).  

**Observations**:  
- The trajectory confirms that `install_screen` succeeds when `runtime_ready` and `glyph_ready` are available (steps 1–3).  
- The failure of `install_pdf` (step 4) does not affect the validity of `screen_ready` and is an untested possibility unrelated to the task’s required output.  

**Unresolved Cases**:  
- The evidence does not rule out potential dependencies on other components (e.g., `layout_ready` or `text_ready`) for `install_screen`, though none were observed in this instance.  
- A single success does not confirm an "always" rule; further testing would validate if additional prerequisites exist.  

**Applicability**:  
This skill applies to workflows requiring `screen_ready` where `runtime_ready` and `glyph_ready` are available. Avoid installing unrelated components (e.g., `pdf_ready`) unless explicitly needed.
</trajectory_skill>

<trajectory_skill id="CU04-R19">


### Provisional Skill: Text Installation Dependency Sequence  
**Supported Rule:** To achieve `text_ready`, install `font_ready`, `glyph_ready`, and `runtime_ready` prior to `install_text`. This sequence aligns with the observed trajectory where these components were installed in order, enabling the final `text_ready` output.  

**Applicability:** This rule applies when the target output is `text_ready` and the available outputs include `font_ready`, `glyph_ready`, and `runtime_ready`. Independent installations may still be reordered, but this sequence was validated in the provided case.  

**Unresolved Cases:**  
- **Alternative Order:** The evidence does not rule out installing `text_ready` without prior dependencies, as the problem allows independent installations. However, this trajectory’s success suggests dependencies may exist.  
- **Resource Constraints:** The observed use of work units (11 → 7) implies resource allocation is critical, but the exact relationship between components and work units remains untested.  

**Observations:**  
- The trajectory successfully installs `text_ready` after `font`, `glyph`, and `runtime` components, with no irreversible failures.  
- Submission was accepted, confirming the sequence’s validity for this instance.  

**Caveat:** A single example cannot establish universal dependencies. Other workflows may succeed with different orders or missing components, but this sequence is a tested path for the given conditions.
</trajectory_skill>

<trajectory_skill id="CU04-R20">


### Skill: Text Installation Completion with Prerequisite Validation  
**Supported Rules:**  
1. **Install Only Required Components:** Install components explicitly needed for the `required_output` (e.g., `text_ready`). Avoid installing unrelated components like `raster` unless their prerequisites are confirmed.  
2. **Dependency Check Before Installation:** Verify that all prerequisites for a component are met before attempting installation. Missing prerequisites (e.g., `raster` requiring an unlisted dependency) can void the image and fail the task.  
3. **Submit Immediately After Completion:** Once the `required_output` (e.g., `text_ready`) is achieved, submit the installation to avoid unintended side effects from additional steps.  

**Observations:**  
- The trajectory successfully installed `glyph`, `font`, and `text` components, achieving the required `text_ready` output.  
- The failed attempt to install `raster` triggered a `missing_processing_prerequisite` error, voiding the image. This rules out the possibility that `raster` was necessary for the task.  
- The starting stock included `runtime_ready`, which was reused but not explicitly required for `text_ready`.  

**Unresolved Cases:**  
- The exact prerequisite for `raster` remains unspecified, leaving ambiguity about whether it could be valid in other contexts.  
- The sequence of installing `glyph` and `font` before `text` suggests a dependency chain, but no explicit rules link these components.  

**Alternative Explanations:**  
- The failure might stem from an unlisted dependency for `raster` (e.g., a missing component like `layout` or `preview`).  
- The task could have been completed earlier by submitting after `text_ready` was achieved, avoiding unnecessary steps.  

**Applicability:**  
This skill applies to tasks where the `required_output` is singular and non-overlapping with optional components. It emphasizes precision in installation steps to prevent irreversible failures.
</trajectory_skill>