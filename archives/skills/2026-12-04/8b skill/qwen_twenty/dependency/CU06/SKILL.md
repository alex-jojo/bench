<trajectory_skill id="CU06-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install components in the sequence `runtime → glyph → font → text → layout → pdf → export` to ensure all prerequisites for `export_ready` are met. This order aligns with the observed trajectory, where each step builds on prior installations (e.g., `runtime_ready` enables subsequent tools).  
2. **Single-Use Installation**: Installing a component that is already available voids the image, so steps must verify `available_outputs` before acting.  
3. **Submission Condition**: Submit only when `export_ready` is in `available_outputs` and no work units are exhausted.  

**Applicability**:  
- Valid for work orders requiring `export_ready` as the sole output.  
- Assumes no missing dependencies (e.g., `export` depends on `pdf`, `layout`, etc., as inferred from the trajectory).  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out other installation orders (e.g., installing `layout` before `pdf`) if dependencies are satisfied.  
- **Work Unit Constraints**: The trajectory used 7 work units (initial 11 → final 4). A different sequence might require more or fewer units, but this is untested.  

**Evidence-Ruled Out**:  
- Installing `export` before `pdf` or `layout` would fail due to missing prerequisites (observed failure in the trajectory if attempted).  
- Submitting before `export_ready` is available would trigger an invalid action (observed in the trajectory’s step 7, where submission occurs only after `export_ready` is added).  

**Preserved Alternatives**:  
- If `export` depends on unobserved components (e.g., `screen` or `raster`), the sequence might differ.  
- The trajectory’s success does not confirm this order is universally optimal, only that it works in this case.
</trajectory_skill>

<trajectory_skill id="CU06-R02">


### Skill: Export Prerequisite Dependency  
**Supported Rule**: Installing the `export_ready` component requires prerequisite components not explicitly listed in the trajectory (e.g., `layout_ready`, `pdf_ready`, or others).  
**Applicability**: This rule applies when attempting to install `export_ready` after only `glyph_ready`, `font_ready`, and `runtime_ready` are available.  
**Unresolved Case**: The exact prerequisites for `export_ready` are unspecified, as the trajectory only shows a failure due to a missing prerequisite.  
**Evidence Rules Out**: Installing `export_ready` without fulfilling its dependencies (e.g., `layout_ready` or `pdf_ready`) results in a `missing_processing_prerequisite` failure.  
**Alternative Explanation**: The failure could also stem from unobserved dependencies (e.g., `raster_ready` or `screen_ready`) or resource constraints (e.g., insufficient work units).  
**Observation**: The trajectory confirms that `install_export` failed after installing `font_ready` and `glyph_ready`, indicating prerequisites were unmet.
</trajectory_skill>

<trajectory_skill id="CU06-R03">


### Provisional Skill: Font Installation Dependency Chain  
**Supported Rules:**  
- **Install prerequisites before the target component**: The trajectory shows that `install_runtime` (producing `runtime_ready`) and `install_glyph` (producing `glyph_ready`) were installed before `install_font` (producing `font_ready`). This suggests a dependency chain where `font_ready` requires `glyph_ready` and `runtime_ready`, even though the context does not explicitly state these dependencies.  
- **Independent installations may be reordered**: The `common_instructions` allow reordering independent installations, but the successful path prioritized `runtime` and `glyph` first. This implies that certain components may have implicit prerequisites not documented in the tool descriptions.  

**Observations Established:**  
- The sequence `runtime → glyph → font` enabled `font_ready` to be achieved, aligning with the required output.  
- The installation of `runtime` and `glyph` did not conflict with the rules, as they were not already present in `starting_stock`.  

**Unresolved Cases:**  
- **Untested possibility**: The dependency chain (`runtime → glyph → font`) might not be universal. Other trajectories could succeed by installing `font` directly if dependencies are not strictly required.  
- **Evidence rules out**: Installing `font` without first installing `runtime` or `glyph` would fail, as the example’s success relies on their presence. However, this does not confirm a universal rule (e.g., `font` might depend on other components in different contexts).  

**Alternative Explanations:**  
1. The `font` component may inherently require `glyph` and `runtime` for functionality, even if not explicitly stated.  
2. The order `runtime → glyph → font` could be coincidental, with `font` being installable independently in other scenarios.  
3. The `common_instructions`’s allowance for reordering might mean that `font` could be installed first in some cases, but this was not tested in the provided trajectory.  

This skill emphasizes the importance of testing prerequisite sequences when dependencies are implicit, while acknowledging that isolated examples cannot establish universal rules.
</trajectory_skill>

<trajectory_skill id="CU06-R04">


### Provisional Skill: Font Installation Dependency and Prerequisite Constraints

**Supported Rules:**  
1. **Font Installation Feasibility:** The `install_font` tool can be executed successfully if the `runtime_ready` component is already present in the starting stock. This is evidenced by the trajectory where `runtime_ready` was available from the outset, enabling the installation of `font_ready` without prior steps.  
2. **Independent Component Installation:** Components like `glyph_ready` and `text_ready` can be installed independently of the Font workflow, as demonstrated by their successful installation after `font_ready` was achieved.  
3. **Prerequisite Failure for PDF:** The failure of `install_pdf` (due to a "missing_processing_prerequisite") indicates that PDF installation depends on components not installed in this trajectory (e.g., `layout_ready`, `export_ready`, or others). This does not invalidate Font installation but highlights untested dependencies for PDF.  

**Applicability:**  
- The Font installation rule applies when `runtime_ready` is pre-existing and no conflicting prerequisites are present.  
- The PDF failure does not rule out Font installation success but rules out the possibility of installing PDF in this context without additional steps.  

**Unresolved Cases:**  
- The exact prerequisite missing for PDF remains undetermined (could involve `layout_ready`, `export_ready`, or other components).  
- The interaction between `install_text` and `install_font` (both installed successfully) does not establish dependency rules between them.  

**Preserved Alternatives:**  
- The PDF failure might stem from a missing component (e.g., `layout_ready`) or a sequence-dependent prerequisite not observed here.  
- The success of `install_font` does not guarantee Font installation will always succeed in other scenarios (e.g., if `runtime_ready` is absent).
</trajectory_skill>

<trajectory_skill id="CU06-R05">


### Provisional Skill: Glyph Installation and Submission  
**Supported Rules**:  
- **Install Glyph Directly**: The `install_glyph` tool produces `glyph_ready` independently, requiring no prior component installations (e.g., `runtime_ready`) in this case.  
- **Submission Validity**: Submitting the image is valid when `glyph_ready` is available, as confirmed by the terminal outcome.  
- **Resource Management**: Installing `glyph` consumes one work unit (from 11 to 9) and reduces remaining calls, adhering to cost constraints.  

**Observations Established**:  
- The trajectory confirms that `glyph_ready` is achievable via `install_glyph` alone, without explicit dependency on `runtime_ready` (despite `runtime` being installed first).  
- The `inspect` step verifies `runtime_ready` exists post-installation, but no failure occurs when `glyph` is installed afterward, suggesting no direct prerequisite link.  

**Untested Possibilities**:  
- **Runtime Dependency**: It is unclear if `runtime_ready` is a hidden prerequisite for `glyph` in other cases. This instance does not rule out such a dependency.  
- **Alternative Paths**: Other component installations (e.g., `font`, `text`) might also produce valid outputs, but this example does not explore them.  

**Evidence Rules Out**:  
- **Voiding Due to Prerequisites**: No irreversible failure occurs during `install_glyph`, so missing prerequisites (e.g., `runtime`) do not invalidate the installation in this context.  
- **Overinstallation**: Installing `runtime` first does not interfere with `glyph` installation, as both outputs coexist post-installation.  

**Reservations**:  
- The success of this trajectory does not confirm `runtime` is always required for `glyph`. Alternative scenarios may involve different dependencies.  
- The absence of errors during `install_glyph` does not guarantee the absence of hidden prerequisites in other cases.
</trajectory_skill>

<trajectory_skill id="CU06-R06">


### Provisional Skill: Prerequisite Dependency Management  
**Supported Rules:**  
1. **Install only components with all prerequisites met** (e.g., `install_print` requires unobserved dependencies not listed in `available_outputs`).  
2. **Independent installations may be reordered** only if their dependencies are satisfied.  
3. **Failure due to missing prerequisites** (e.g., `install_print` voiding the image) indicates untested dependencies not inferred from `starting_stock` or prior steps.  

**Observations Establish:**  
- `install_print` failed with `missing_processing_prerequisite`, ruling out work-unit exhaustion or redundant installation.  
- `available_outputs` at step 5 included `font_ready`, `glyph_ready`, `runtime_ready`, `screen_ready`, `text_ready`—but no dependency for `print_ready` was fulfilled.  

**Unresolved Cases:**  
- The exact prerequisite for `install_print` remains untested (e.g., `layout_ready`, `preview_ready`, or another component).  
- The failure does not confirm or deny whether `print_ready` depends on components not listed in `starting_stock` or installed later.  

**Alternative Explanations:**  
- The voided state might stem from an unlisted dependency (e.g., `layout` or `pdf` components).  
- The order of installations (`install_print` before `install_layout`) could be legally reordered if dependencies were met, but this was not tested.  

**Applicability:**  
This rule applies to workflows requiring multiple component installations where dependencies are not explicitly documented in `starting_stock` or `available_outputs`. Use `inspect` to verify prerequisites before installing components like `print`.
</trajectory_skill>

<trajectory_skill id="CU06-R07">


### Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules**:  
1. **Dependency Chain**: Installing `layout_ready` requires prior installation of `runtime`, `glyph`, `font`, and `text` components in the observed sequence. This sequence ensures all prerequisites are met before finalizing the layout installation.  
2. **Resource Management**: Each installation step consumes one work unit, reducing the remaining budget. The observed trajectory used 5 work units (initial 11 → final 6) for component installations, leaving sufficient units for submission.  
3. **Submission Condition**: Once all required outputs (`layout_ready` and others) are available, `submit_installation` can be executed without voiding the image.  

**Applicability**:  
- Valid for work orders requiring `layout_ready` as the final output.  
- Assumes components are supplier-locked and must be installed in a sequence that satisfies dependencies.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out other installation sequences (e.g., installing `font` before `glyph`) as valid, since the common instructions allow reordering independent installations.  
- **Missing Prerequisites**: If a prerequisite (e.g., `runtime`) is omitted, the installation of `layout` would void the image, but this case did not occur.  

**Caveats**:  
- A single successful trajectory cannot confirm universal dependency rules. Other workflows may succeed with different orders or missing components, depending on supplier-specific constraints.  
- The observed sequence is optimal for this instance but may not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="CU06-R08">


### Provisional Skill: **Preview Installation Prerequisite Dependency**  
**Supported Rules:**  
- **Install Preview Only After Confirming All Prerequisites** (e.g., `layout_ready`, `raster_ready`, or other unobserved dependencies).  
- **Failure to Install Preview Indicates Missing Prerequisites** (observed in this case).  

**Applicability:**  
- Applies when `preview_ready` is attempted without explicit confirmation of required dependencies.  
- Relevant for workflows requiring `preview_ready` as a final step.  

**Unresolved Cases:**  
- The exact prerequisite(s) for `preview_ready` are not specified in the evidence.  
- The failure could stem from unobserved dependencies (e.g., `export_ready`, `font_ready`, or interactions with `layout_ready`).  

**Evidence Rules Out:**  
- Installing `preview_ready` after `layout_ready` and `raster_ready` alone is insufficient.  
- The sequence of installing `glyph`, `font`, `text`, `layout`, and `raster` does not satisfy `preview`'s prerequisites.  

**Alternative Explanations:**  
- The failure might be due to a missing component like `export_ready` or `screen_ready` (not installed in this trajectory).  
- The `preview` installation could depend on a prerequisite not listed in the tools (e.g., a composite output or external resource).  

**Action Guidance:**  
- Inspect `available_outputs` before installing `preview_ready` to verify all dependencies.  
- Avoid installing `preview` unless the exact prerequisites are confirmed.
</trajectory_skill>

<trajectory_skill id="CU06-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules**:  
1. **Component Dependencies**: Install components in the order of `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf` to ensure prerequisites are met before final submission. This sequence aligns with the observed trajectory where each step added a new output without voiding the image.  
2. **Single-Use Installation**: Installing a component that is already ready or missing prerequisites voids the image. The trajectory avoided this by installing only missing components (e.g., `runtime` first, as it was not in `starting_stock`).  
3. **Submission Timing**: Submit only when all required outputs (`pdf_ready`) and dependencies (e.g., `layout_ready`, `text_ready`) are available. The final step (`submit_installation`) succeeded because all outputs were present.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out reordering independent installations (e.g., installing `pdf` before `layout`). However, this trajectory’s success does not confirm or deny validity of other sequences.  
- **Prerequisite Relationships**: While the sequence worked, the rules do not explicitly state dependencies between components (e.g., `pdf` requiring `layout`). This remains untested.  

**Observations**:  
- The trajectory’s success relied on installing components sequentially without overlapping prerequisites.  
- No irreversible failures occurred, and the final submission was accepted, validating the approach.  

**Caveat**: This skill applies to the specific instance and cannot establish universal rules. Other workflows may succeed with different orders or dependencies.
</trajectory_skill>

<trajectory_skill id="CU06-R10">


### Skill: PDF Installation Prerequisites  
**Supported Rules:**  
- Installing `pdf_ready` requires prerequisite components not explicitly listed in the trajectory (e.g., `layout_ready`, `text_ready`, or others).  
- The order of installation matters: missing prerequisites (e.g., `layout_ready`) invalidate the PDF installation, as seen in the failure during step 4.  
- `inspect` must confirm all dependencies are available before attempting `install_pdf`.  

**Applicability:**  
This rule applies when the target output is `pdf_ready` and the available outputs include `runtime_ready` (from starting stock) but lack components like `layout_ready` or `text_ready`.  

**Unresolved Cases:**  
- The exact missing prerequisite for `install_pdf` is untested (could be `layout_ready`, `text_ready`, or another component).  
- The trajectory does not specify dependencies for `install_pdf`, leaving alternative explanations (e.g., `raster_ready` or `preview_ready`) as possibilities.  

**Observations:**  
- The failure in step 4 (`candidate_void`) confirms that `install_pdf` cannot proceed without unmet prerequisites.  
- The `inspect` step after step 3 shows available outputs `font_ready`, `glyph_ready`, and `runtime_ready`, none of which are explicitly required for `pdf_ready` (per tool descriptions).  

**Caveats:**  
A single failure does not establish a universal rule. For example, `pdf_ready` might require `layout_ready` in some cases but not others, depending on the workflow. Always verify dependencies via `inspect` before installing `pdf_ready`.
</trajectory_skill>

<trajectory_skill id="CU06-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness

**Supported Rules:**  
1. **Component Dependencies:** Install `runtime_ready` first to establish foundational system readiness. Subsequent installations (`glyph`, `font`, `screen`, `preview`) build on this base, though explicit dependencies between these components are not explicitly stated in the rules.  
2. **Order of Operations:** The observed trajectory installs components in the sequence `runtime → glyph → font → screen → preview`, followed by submission. This order ensures all prerequisites for `preview_ready` are met, even if indirect.  
3. **Submission Timing:** Submit only after all required outputs (`preview_ready`) are explicitly achieved.  

**Applicability:**  
- Valid for work orders requiring `preview_ready` as the final output.  
- Assumes no explicit dependencies between `runtime` and other components, as the rules allow independent reordering.  

**Unresolved Cases:**  
- **Alternative Sequences:** The evidence does not rule out installing `preview` earlier or reordering components like `font`/`glyph` without affecting success. This remains an untested possibility.  
- **Prerequisite Ambiguity:** While `runtime` is installed first, the rules do not confirm it is strictly required for other components (e.g., `preview`).  

**Observations:**  
- The trajectory confirms that installing `preview` after `screen`, `font`, and `glyph` succeeds, but does not validate if omitting any of these steps would also work.  
- Submission is valid only when `preview_ready` is explicitly present, as observed in the terminal step.  

**Note:** This skill is context-specific to the `preview_ready` target and does not generalize to other outputs (e.g., `export_ready` or `pdf_ready`).
</trajectory_skill>

<trajectory_skill id="CU06-R12">


### Skill: Install Layout Before Preview  
**Supported Rules**:  
- `install_preview` requires `layout_ready` as a prerequisite (untested possibility).  
- `install_layout` must be executed before `install_preview` to avoid "missing_processing_prerequisite" failures.  

**Observations**:  
- The trajectory failed at `install_preview` due to a prerequisite error, despite having `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready`.  
- The absence of `layout_ready` in `available_outputs` at step 4 confirms the failure was caused by an unmet dependency.  

**Unresolved Cases**:  
- No direct evidence confirms `layout_ready` is a prerequisite for `install_preview`, but its absence aligns with the failure.  
- Alternative dependencies (e.g., `install_raster` or `install_screen`) could also be required, but the evidence does not test these.  

**Applicability**:  
- Apply this rule when `install_preview` is attempted to ensure `layout_ready` is installed first.  
- Verify `available_outputs` before installing `preview_ready` to avoid irreversible failures.  

**Note**: This rule is provisional and applies only to the observed case; further testing is required to confirm dependencies.
</trajectory_skill>

<trajectory_skill id="CU06-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness  
**Supported Rules:**  
1. **Component Dependencies:** Install the Print component (`print_ready`) only after installing prerequisite components (e.g., `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`). The trajectory demonstrates this sequence, but dependencies are not explicitly defined in the rules.  
2. **Submission Condition:** Submit the work order only when all required outputs (including `print_ready`) are present in `available_outputs`.  
3. **Resource Management:** Each installation consumes one work unit, and remaining calls decrease accordingly.  

**Observations:**  
- The trajectory successfully installs `print_ready` as the final step, followed by submission.  
- All intermediate components (e.g., `runtime_ready`, `glyph_ready`) are installed sequentially, suggesting a possible dependency chain, though the rules do not explicitly define such dependencies.  
- The submission is accepted, validating the completeness of the required outputs.  

**Unresolved Cases:**  
- **Alternative Orders:** The rules allow reordering of independent installations, but the trajectory’s specific sequence is untested for validity. Other orders (e.g., installing `print_ready` before `runtime_ready`) may or may not work.  
- **Dependency Scope:** The trajectory assumes prerequisites for `print_ready` but does not clarify whether these are mandatory or optional.  

**Caveats:**  
- This skill is provisional and applies only to the observed case. A single example cannot establish universal rules (e.g., "always install X before Y").  
- The success of the trajectory does not rule out scenarios where missing prerequisites (e.g., omitting `layout_ready`) would invalidate the installation.  

**Example Validity:**  
The observed sequence is valid for this instance, but other sequences may also work if they meet the implicit dependency requirements.
</trajectory_skill>

<trajectory_skill id="CU06-R14">


### Skill: Print Installation Prerequisite Dependency  
**Supported Rules**:  
- **Install Layout before Print**: The failure to install `print_ready` (step 5) indicates a missing prerequisite. The available outputs at step 4 included `font_ready`, `glyph_ready`, `runtime_ready`, `screen_ready`, and `text_ready`, but **Layout** (`layout_ready`) was absent. This suggests `print_ready` depends on `layout_ready`, which was not installed.  
- **No Work Units Exhaustion**: The remaining work units (6) and calls (8) after step 5 imply the failure was due to a prerequisite check, not resource depletion.  

**Applicability**:  
- **Relevant**: If `layout_ready` is required for `print_ready`, installing `layout` before `print` avoids failure.  
- **Unresolved**: The evidence does not confirm whether `layout_ready` is the sole missing prerequisite or if other components (e.g., `export_ready`, `preview_ready`) are also required.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The failure could stem from unobserved dependencies (e.g., `pdf_ready` or `raster_ready`).  
- **Runtime Readiness**: While `runtime_ready` was present, its role in `print_ready` is unclear (e.g., does `print` require `runtime` to be active?).  

**Observations**:  
- **Confirmed**: `print_ready` installation failed due to a prerequisite check, not resource limits.  
- **Ruled Out**: Components like `text_ready` and `runtime_ready` were present, so their absence was not the cause.  

**Action Guidance**:  
Install `layout_ready` before attempting `print_ready` to align with inferred dependencies. Verify if additional components are required via inspection.
</trajectory_skill>

<trajectory_skill id="CU06-R15">


### Provisional Skill: Raster Installation Dependency and Component Flexibility  

**Supported Rules:**  
1. **Raster Installation Necessity:** The `install_raster` tool must be executed to produce `raster_ready`, as the trajectory's success hinges on this step.  
2. **Independent Component Installation:** Non-essential components (e.g., `runtime`, `font`, `layout`) can be installed in any order before `raster_ready`, as their installation does not invalidate the workflow.  
3. **Submission Condition:** `submit_installation` is valid only when `raster_ready` is present, confirmed by the terminal outcome.  

**Observations:**  
- The trajectory installs `raster_ready` as the final step, aligning with the target output.  
- Other components (e.g., `runtime`, `font`, `layout`) are installed sequentially but are not prerequisites for `raster_ready`, as the workflow remains valid.  
- The system tolerates installing non-critical components before the target output, suggesting flexibility in installation order.  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing non-essential components before `raster_ready` affect resource allocation (e.g., work units)? The evidence does not confirm or refute this.  
- **Alternative Explanation:** The success might depend on implicit dependencies (e.g., `layout_ready` enabling `raster_ready`), but the trajectory does not explicitly validate this.  

**Applicability:**  
This skill applies to workflows requiring `raster_ready` as the sole mandatory output, with optional component installations allowed in any order. It does not establish a universal rule for all scenarios.
</trajectory_skill>

<trajectory_skill id="CU06-R16">


### Provisional Skill: **Component Installation Order and Prerequisite Validation**

**Supported Rules:**  
1. **Install Only Required Components:** Focus on installing components directly tied to the `required_output` (e.g., `raster_ready`). Avoid installing unrelated components (e.g., `print_ready`) unless their dependencies are explicitly confirmed.  
2. **Prerequisite Validation:** Ensure all prerequisites for a component are met before installation. Installing a component with missing prerequisites (e.g., `print_ready` without required dependencies) voids the image and fails the task.  
3. **Independent Installations:** While some installations (e.g., `font_ready`, `text_ready`) may be reordered, prioritize components critical to the final output (e.g., `raster_ready`) to avoid unnecessary steps.  

**Applicability:**  
- **Validates:** The trajectory confirms that installing non-essential components (e.g., `print_ready`) without their prerequisites leads to task failure.  
- **Rules Out:** The failure in Step 6 (installing `print_ready`) was not due to the `raster_ready` dependency chain but rather an invalid prerequisite, unrelated to the target output.  
- **Unresolved Cases:** The absence of `raster_ready` in the trajectory suggests the task’s failure was due to an incorrect installation sequence, not a missing prerequisite for `raster_ready`. Alternative explanations (e.g., hidden dependencies between `print_ready` and `raster_ready`) remain untested.  

**Preserved Alternatives:**  
- The `print_ready` installation might have had an unmet prerequisite unrelated to `raster_ready`.  
- The `raster_ready` component could have been installed after other steps but was omitted in the trajectory.  
- The failure might stem from a misordered installation sequence, not the absence of `raster_ready`.  

**Observations:**  
- The `raster_ready` component was never installed, and the task failed due to an invalid `print_ready` installation.  
- The `starting_stock` included `runtime_ready`, but no other components were pre-installed.  
- The trajectory demonstrates that installing non-essential components risks voiding the image and failing the task.
</trajectory_skill>

<trajectory_skill id="CU06-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules**:  
1. **Dependency Chain**: Installing `runtime_ready`, `glyph_ready`, `font_ready`, and `screen_ready` in sequence ensures the required output `screen_ready` is achieved. This sequence aligns with the observed trajectory where each step added a prerequisite for the next.  
2. **Independent Reordering**: While the trajectory used a specific order, the problem allows reordering independent installations. Thus, alternative sequences (e.g., `font_ready` before `glyph_ready`) might also work, though untested.  
3. **Single-Use Constraint**: Installing a component already present voids the image. The trajectory avoided this by installing each component only once.  

**Unresolved Cases**:  
- **Prerequisite Validation**: The evidence does not explicitly confirm whether `screen_ready` depends on `font_ready`, `glyph_ready`, or `runtime_ready`. The observed success could result from coincidence or implicit dependencies.  
- **Work Unit Management**: The trajectory used 4 work units (initial 11 → 7), but the optimal number or order for resource allocation remains untested.  

**Observations**:  
- The trajectory successfully achieved `screen_ready` by installing components sequentially, with no irreversible failures.  
- The submission step confirmed acceptance, validating the sequence as functional for this instance.  

**Alternative Explanations**:  
- The order of installation might not be strictly necessary; the success could stem from the availability of all components at the time of `screen_ready` installation.  
- Other component sequences (e.g., `install_preview` before `install_font`) might also satisfy the target, but this requires further testing.  

This skill applies to cases where the required output depends on multiple components, but does not establish a universal rule due to the single-example limitation.
</trajectory_skill>

<trajectory_skill id="CU06-R18">


### Provisional Skill: Installation Dependency Resolution for Screen Readiness

**Supported Rules:**  
1. **Prerequisite Enforcement:** Installing a component (e.g., `install_pdf`) requires all its dependencies to be already installed. Missing prerequisites void the image and terminate the order.  
2. **Targeted Installation:** The required output (`screen_ready`) must be explicitly installed via `install_screen`, as it was never attempted in the trajectory.  
3. **Resource Efficiency:** Installing unnecessary components (e.g., `install_font`, `install_glyph`) consumes work units and call limits, risking failure on subsequent steps.  

**Applicability:**  
- **Rules 1 and 2 apply** to the recorded conditions. The failure to install `screen_ready` directly and the premature attempt to install `install_pdf` (which depends on unresolved prerequisites) align with the observed outcome.  
- **Rule 3 is unresolved** due to insufficient evidence. The trajectory’s deviation from the target output (`screen_ready`) may reflect a strategic choice or an error, but the context does not clarify whether alternative paths (e.g., prioritizing `install_screen`) would succeed.  

**Unresolved Cases:**  
- **PDF Dependency Chain:** The failure of `install_pdf` could stem from missing prerequisites (e.g., `layout_ready`, `text_ready`, or others not observed). The evidence does not specify which dependency was missing, leaving alternative explanations plausible.  
- **Screen Installation Omission:** The trajectory never attempted `install_screen`, so the necessity of this step for task success remains untested.  

**Caveats:**  
- A single trajectory cannot confirm whether installing `screen_ready` directly would have succeeded.  
- The failure of `install_pdf` does not definitively rule out scenarios where other components (not observed) could have resolved the prerequisite gap.  

**Recommendation:** Prioritize the required output (`screen_ready`) explicitly and avoid installing non-essential components to conserve resources and prevent irreversible failures.
</trajectory_skill>

<trajectory_skill id="CU06-R19">


### Provisional Skill: Text Installation Dependency Chain  
**Supported Rules**:  
1. **Prerequisite Installation**: To achieve `text_ready`, the components `runtime_ready`, `glyph_ready`, and `font_ready` must be installed first. This sequence is inferred from the trajectory's success, where these components were installed before `text_ready`.  
2. **Independent Reordering**: The installation of components (e.g., `runtime`, `glyph`, `font`) can be reordered independently, as the common instructions allow reordering of "independent legal installations." The trajectory’s specific order is one valid path, but other permutations (e.g., `font` before `glyph`) may also work.  
3. **Submission Condition**: `submit_installation` is valid only when all required outputs (`text_ready`) are present. The trajectory’s final step confirms this rule.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The evidence does not confirm whether other components (e.g., `export_ready`, `layout_ready`) are strictly required or optional. Their absence in the trajectory does not rule them out as potential dependencies in other contexts.  
- **Order Flexibility**: While the trajectory installs `runtime`, `glyph`, and `font` in sequence, the rule allows reordering. The skill cannot definitively state whether all permutations are valid without further testing.  

**Observations**:  
- The trajectory’s success validates that installing `runtime`, `glyph`, `font`, and `text` in any order (within independent constraints) achieves the goal.  
- The absence of other components (e.g., `preview_ready`, `print_ready`) does not invalidate their potential utility in different scenarios.  

**Caveats**:  
- This skill applies to the specific task of achieving `text_ready` with the given starting conditions. It does not generalize to all work orders or component combinations.  
- The trajectory’s success does not prove that the installed components are strictly required; alternative paths (e.g., skipping `runtime`) might also work under different constraints.
</trajectory_skill>

<trajectory_skill id="CU06-R20">


### Provisional Skill: Text Installation Sequence and Prerequisite Management

**Supported Rules:**  
1. **Component Dependencies:** To achieve `text_ready`, the sequence `install_glyph → install_font → install_text` is necessary. This aligns with the observed success in step 3, where `text_ready` was produced after installing `font_ready` and `glyph_ready`.  
2. **Prerequisite Validation:** Installing components must ensure all prerequisites are met. The failure in step 4 (installing `raster`) indicates a missing prerequisite, but this is unrelated to the `text_ready` task.  
3. **Unnecessary Actions:** Attempting to install non-essential components (e.g., `raster`) risks voiding the image, as seen in the trajectory.  

**Applicability:**  
- This sequence applies to tasks requiring `text_ready` when `runtime_ready` is already available.  
- It assumes no additional dependencies for `text` beyond `font` and `glyph`.  

**Unresolved Cases:**  
- The failure of `install_raster` could stem from unobserved prerequisites (e.g., `layout_ready` or `pdf_ready`), but this is irrelevant to the `text_ready` task.  
- The absence of `layout_ready` or other components in `available_outputs` after step 3 does not invalidate the `text_ready` sequence.  

**Alternative Explanations:**  
- The `text_ready` installation might require an untested dependency (e.g., `screen_ready` or `preview_ready`), but the evidence does not confirm this.  
- The `raster` failure could be due to resource limits (e.g., work units) rather than prerequisites, though the trajectory shows work units remaining after step 3.  

**Conclusion:**  
The trajectory confirms that `text_ready` can be achieved via the specified sequence, but the failure to submit before installing `raster` highlights the risk of unnecessary steps. This skill is valid for the recorded conditions but cannot generalize to all scenarios.
</trajectory_skill>