<trajectory_skill id="CU11-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules**:  
1. **Component Dependencies**: Install components in the order `runtime → glyph → font → layout → pdf → export` to ensure prerequisite satisfaction and avoid voiding the image. Each step adds a new output to `available_outputs`, reducing work units by 1 per installation.  
2. **Submission Condition**: Submit only after `export_ready` is installed, as confirmed by the terminal observation of `publication_accepted`.  
3. **Resource Management**: Use work units efficiently (1 per installation), ensuring no overuse (initial 11 units → final 5 units remaining).  

**Applicability**:  
- Valid for work orders requiring `export_ready` as the sole output, with no pre-existing components in `starting_stock`.  
- Assumes components are supplier-locked and installation order does not violate legal constraints (e.g., reordering independent installations).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out other installation sequences (e.g., installing `layout` before `font`) if dependencies exist. The observed order may reflect a heuristic rather than a strict dependency chain.  
- **Irreversible Failures**: No failed steps were recorded, so the skill cannot generalize to scenarios with missing prerequisites or resource exhaustion.  
- **Generalization**: This trajectory does not establish an "always" rule for component order; success depends on the specific component interdependencies and starting conditions.  

**Observations**:  
- Each installation step incrementally built `available_outputs` without voiding the image.  
- The final submission succeeded only after `export_ready` was installed, confirming it as the required_output.  
- No invalid actions or irreversible failures occurred, preserving the image until submission.  

**Untested Possibilities**:  
- Installing `export` earlier without prior components might void the image (not tested here).  
- Reordering non-sequential installations (e.g., `pdf` before `layout`) could yield different outcomes.  

**Conclusion**: The observed sequence works for this case, but alternative paths remain possible. The skill emphasizes the observed workflow while acknowledging limitations in generalization.
</trajectory_skill>

<trajectory_skill id="CU11-R02">


### Skill: Install Export Only After Ensuring All Required Prerequisites Are Met  
**Supported Rules:**  
- **Dependency Check:** Before installing `export_ready`, verify that all prerequisite components (e.g., `layout_ready`, `text_ready`, or others) are installed. The failure in this case suggests a missing prerequisite, though the exact dependency is untested.  
- **Work Unit Management:** Ensure sufficient work units remain for installation attempts. In this instance, 9 work units were available when `install_export` failed, ruling out work unit exhaustion as the cause.  
- **Prerequisite Validation:** If `install_export` fails with `missing_processing_prerequisite`, recheck available outputs and install any missing components (e.g., `layout_ready`, `text_ready`) before retrying.  

**Unresolved Cases:**  
- **Unknown Dependencies:** The exact prerequisites for `export_ready` are not specified in the tool descriptions, leaving alternative explanations (e.g., missing `layout_ready` or `text_ready`) untested.  
- **Order of Operations:** While `install_glyph` and `install_font` succeeded, their relevance to `export_ready` remains unclear. Independent installations may still be reordered, but this case does not confirm validity.  

**Observations:**  
- `install_export` failed due to a prerequisite issue, not resource constraints.  
- `glyph_ready` and `font_ready` were installed but did not resolve the dependency gap.  
- The starting stock included `runtime_ready`, which may or may not be a prerequisite for `export_ready`.  

**Action Guidance:**  
Always inspect available outputs before installing `export_ready`. If `install_export` fails, prioritize installing components like `layout_ready` or `text_ready` (based on common workflows) before retrying.
</trajectory_skill>

<trajectory_skill id="CU11-R03">


### Provisional Skill: Sequential Component Installation for Font Readiness

**Supported Rules:**  
1. **Order of Installation:** Installing `runtime_ready`, then `glyph_ready`, followed by `font_ready`, ensures successful submission. This sequence aligns with observed steps where each component's installation incrementally builds toward the required output.  
2. **Prerequisite Dependency:** The trajectory implies that `font_ready` may depend on prior installations (e.g., `runtime_ready` and `glyph_ready`), as their absence would void the image. However, this dependency is not explicitly defined in the rules.  
3. **Submission Condition:** All required outputs (`font_ready`) must be available before submission. The observed success confirms that completing the installation chain satisfies this condition.  

**Applicability:**  
- Valid for work orders requiring `font_ready` as the sole output, assuming no additional dependencies.  
- Applicable when starting_stock is empty, as all components must be installed from scratch.  

**Unresolved Cases:**  
- **Alternative Sequences:** Installing `font_ready` directly without `runtime_ready` or `glyph_ready` remains untested. While the evidence does not rule this out, it could fail due to missing prerequisites (per the "single-use" rule).  
- **Dependency Scope:** The observed sequence may reflect a specific dependency chain (e.g., `runtime` → `glyph` → `font`), but the rules do not clarify whether these are mandatory or optional.  

**Caveats:**  
- A single successful example (this trajectory) does not establish universal rules. Other sequences might also work, but they require validation.  
- The "starting_stock" explicitly states no pre-installed components, so all steps in this trajectory are necessary for this instance.  

**Observations:**  
- `install_runtime` (step 1) and `install_glyph` (step 2) were critical for enabling `font_ready` (step 3).  
- Submission (step 4) succeeded only after all required outputs were available.  

This skill prioritizes the observed sequence but preserves alternative explanations for dependencies and order.
</trajectory_skill>

<trajectory_skill id="CU11-R04">


### Skill: Font Installation Dependency and Prerequisite Validation  
**Supported Rules:**  
1. **Font Installation Requires Glyph**: The trajectory confirms that `install_font` succeeds only after `install_glyph` is completed (steps 1–2). This establishes a dependency chain where `glyph_ready` must precede `font_ready`.  
2. **Prerequisite Enforcement**: Installing `install_pdf` failed due to a `missing_processing_prerequisite` (step 4), indicating that components like PDF may depend on unmet requirements (e.g., `layout_ready`, `raster_ready`, or others not installed). This rules out installing PDF without its prerequisites in this context.  

**Unresolved Cases:**  
- **PDF Dependency Ambiguity**: The failure of `install_pdf` does not definitively rule out its installability in other scenarios where its prerequisites (e.g., `layout_ready`, `raster_ready`, or `print_ready`) are met.  
- **Independent Installations**: The trajectory allows reordering of independent installations (e.g., `install_text` after `install_font`), but dependencies like `glyph_ready` for `font_ready` must be strictly followed.  

**Observations Preserved:**  
- `install_font` succeeds when `glyph_ready` is available.  
- `install_pdf` failure is tied to unmet prerequisites, not the Font installation itself.  
- The starting stock included `runtime_ready`, which was not required for the Font task.  

This skill applies to workflows requiring sequential component installation with explicit dependencies, while preserving flexibility for untested prerequisites in other contexts.
</trajectory_skill>

<trajectory_skill id="CU11-R05">


### Provisional Skill: Glyph Installation Prerequisite  
**Supported Rule**: Installing the `runtime` component is a prerequisite for installing the `glyph` component in this instance.  
**Applicability**: This rule applies specifically to the scenario where the target output is `glyph_ready` and the starting state has no pre-installed components. The observed trajectory shows that `runtime_ready` must be installed before `glyph_ready` can be successfully produced.  

**Observations**:  
- **Step 1**: Installing `runtime` produces `runtime_ready`, which is then available for subsequent steps.  
- **Step 3**: Installing `glyph` succeeds only after `runtime` is already installed, indicating a dependency.  
- **Outcome**: The task succeeds when `runtime` and `glyph` are installed in sequence, confirming the dependency in this case.  

**Unresolved Cases**:  
- **Alternative Explanation**: The `glyph` installation might not inherently require `runtime`, but the observed sequence coincidentally installed `runtime` first. This possibility remains untested without further evidence.  
- **Generalization Risk**: This dependency may not hold in other workflows with different starting conditions or component interactions.  

**Rule Scope**: This skill is **not** a universal rule but a context-specific observation from the provided trajectory. It highlights the importance of checking dependencies (e.g., via `inspect`) before installing components.
</trajectory_skill>

<trajectory_skill id="CU11-R06">


### Skill: Component Installation Dependency Management  
**Supported Rules**:  
1. **Prerequisite Validation**: Install components only after confirming all required prerequisites are met (e.g., `print_ready` may depend on `layout_ready` or `text_ready`).  
2. **Order Sensitivity**: Independent installations can be reordered, but dependencies must be resolved before attempting to install a component (e.g., `print_ready` failed due to an unmet prerequisite).  
3. **Resource Availability**: Check `available_outputs` before installation to avoid voiding the image (e.g., `print_ready` was attempted without its required dependency).  

**Applicability**:  
- Validates when components like `print_ready` fail due to missing prerequisites (e.g., `layout_ready` or `text_ready` not being installed).  
- Rules out installing `print_ready` without confirming its dependencies (e.g., `layout_ready` was installed, but another component like `raster_ready` or `preview_ready` may have been required).  

**Unresolved Cases**:  
- The exact prerequisite for `print_ready` is unclear (could be a hidden dependency or an unlisted component).  
- The failure does not establish a universal rule for `print_ready` but highlights the necessity of dependency checks.  

**Observations**:  
- `print_ready` installation failed at step 5 with `missing_processing_prerequisite`, despite `layout_ready`, `text_ready`, and other components being available.  
- The task failed to meet the goal of delivering `glyph_ready` due to the failed installation, but `glyph_ready` was already installed in step 1.  

**Preserved Alternatives**:  
- `print_ready` might require a component not listed in `available_outputs` (e.g., `raster_ready` or `screen_ready`).  
- The failure could stem from a missing resource (e.g., work units) or an unmet legal installation order.
</trajectory_skill>

<trajectory_skill id="CU11-R07">


### Provisional Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules:**  
1. **Component Dependencies:** Install `runtime`, `glyph`, `font`, and `layout` in sequence to ensure prerequisites are met for `layout_ready`.  
2. **Resource Management:** Each installation consumes one work unit, requiring careful tracking to avoid exceeding limits.  
3. **Submission Condition:** All required outputs (`layout_ready`) must be present before submitting.  

**Observations:**  
- The trajectory successfully installs `runtime`, `glyph`, `font`, and `layout` in order, with each step increasing the process score and confirming component readiness.  
- The final submission accepts the task, validating the sequence.  

**Unresolved Cases:**  
- **Alternative Orders:** The evidence does not rule out other installation sequences (e.g., installing `layout` before `font` or `glyph`) if dependencies exist. However, the observed success suggests that the sequence tested here is valid.  
- **Prerequisite Dependencies:** The rules do not explicitly state dependencies between components, leaving open the possibility that some installations require prior steps.  

**Caveats:**  
- A single successful trajectory cannot confirm an "always" rule; other sequences may or may not work.  
- The skill assumes independence among installations but does not account for hidden dependencies.  

This skill is applicable when the target output is `layout_ready` and the starting state has no pre-installed components.
</trajectory_skill>

<trajectory_skill id="CU11-R08">


### Provisional Skill: Layout Installation and Prerequisite Management

**Supported Rules:**  
1. **Required Output Achievement:** Installing the `layout_ready` component directly fulfills the target output, as confirmed by the successful installation in step 4.  
2. **Dependency Isolation:** Independent installations (e.g., `font_ready`, `text_ready`, `raster_ready`) do not inherently depend on the `layout_ready` component, but their installation may introduce untested prerequisites.  
3. **Prerequisite Failure:** The failure in step 6 (installing `export_ready`) was caused by a missing prerequisite, not the `layout_ready` installation itself. This rules out `layout_ready` as the root cause of the failure.  

**Observations:**  
- The `layout_ready` component was successfully installed (step 4) with no prior errors, confirming it meets the required output.  
- Subsequent installations (e.g., `raster_ready`, `export_ready`) introduced dependencies not accounted for in the initial task, leading to a voided candidate.  
- The `starting_stock` included `runtime_ready`, which may have been a prerequisite for some components but not explicitly tied to `layout_ready`.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisite missing during `export_ready` installation (e.g., `pdf_ready` or `preview_ready`) remains unspecified, as the trajectory does not detail the error.  
- **Alternative Explanation:** The failure might stem from a system-wide prerequisite (e.g., insufficient work units or resource conflicts) rather than a direct dependency of `export_ready`.  

**Recommendation:**  
Stop installation after achieving the required output (`layout_ready`) to avoid introducing unverified dependencies. Submit the image immediately upon fulfilling the target to prevent cascading failures.
</trajectory_skill>

<trajectory_skill id="CU11-R09">


### Provisional Skill: PDF Installation Dependency Sequence  
**Supported Rules:**  
- **Prerequisite Order:** The successful installation of `pdf_ready` in this case required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `layout_ready`. This sequence aligns with the observed trajectory where these components were installed before `pdf_ready`.  
- **Independent Reordering:** The common instructions allow independent installations to be reordered, but this example demonstrates a valid sequence. Other sequences may also work if dependencies are met, though this is untested.  
- **Single-Use Constraint:** Installing a component that is already available voids the image, so each component must be installed exactly once.  

**Observations:**  
- The trajectory shows that `pdf_ready` was installed after four other components, suggesting they may be prerequisites. However, the problem does not explicitly define dependencies, so this is inferred from the sequence.  
- The submission succeeded only after all required outputs (including `pdf_ready`) were available, confirming that the final step was valid.  

**Unresolved Cases:**  
- **Alternative Dependencies:** It is possible that `pdf_ready` does not strictly require the prior components, and the observed sequence was coincidental. This remains untested.  
- **Resource Constraints:** The work units and calls were sufficient in this case, but the skill does not address scenarios with limited resources.  

**Applicability:**  
This rule applies to work orders requiring `pdf_ready` where the components `runtime`, `glyph`, `font`, and `layout` are prerequisites. However, it does not establish a universal dependency rule.
</trajectory_skill>

<trajectory_skill id="CU11-R10">


### Skill: PDF Installation Prerequisites  
**Supported Rules**:  
- **Dependency Check**: Installing `pdf_ready` requires all prerequisite components (e.g., `layout_ready`, `text_ready`, or others not explicitly listed) to be installed first.  
- **Order Sensitivity**: The sequence of installation may affect success, as missing intermediate steps can void the candidate image.  
- **Resource Availability**: Installing `pdf_ready` consumes a work unit and reduces remaining calls, so prioritize prerequisites before attempting it.  

**Applicability**:  
- Valid if `pdf_ready` fails due to unmet dependencies (as observed in this case).  
- Irrelevant if `pdf_ready` is installed without prerequisites, but this scenario rules out such a possibility.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `pdf_ready` depend on components not listed in the tools (e.g., `layout_ready` or `text_ready`)? The evidence does not confirm or deny this.  
- **Alternative Explanation**: The failure might stem from a missing prerequisite not directly tied to the installed components (`font_ready`, `glyph_ready`, `runtime_ready`), requiring further inspection.  

**Observations**:  
- The trajectory shows `install_pdf` failed with `missing_processing_prerequisite` after installing `font_ready` and `glyph_ready`, but not `layout_ready` or `text_ready`.  
- The `inspect` step confirmed available outputs but did not identify missing dependencies, suggesting the rules do not explicitly mandate these components.  

**Note**: This case does not establish a universal rule for `pdf_ready` dependencies but highlights the necessity of verifying prerequisites before installation.
</trajectory_skill>

<trajectory_skill id="CU11-R11">


### Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules:**  
1. **Dependency Chain:** Install components in the order `Runtime → Glyph → Font → Layout → PDF → Screen → Preview` to ensure all prerequisites for `preview_ready` are met. Each step adds a component that enables subsequent installations or directly contributes to the final output.  
2. **Resource Management:** Each installation consumes one work unit, requiring careful tracking to avoid depletion before submission.  
3. **Submission Timing:** Submit only after all required outputs (including `preview_ready`) are installed and verified.  

**Observations:**  
- The trajectory successfully installs components incrementally, with each step increasing `available_outputs` and reducing work units.  
- The final submission was accepted after `preview_ready` was added, confirming the sequence meets the target.  

**Unresolved Cases:**  
- **Alternative Orders:** Independent installations (e.g., installing `Preview` earlier) might work if dependencies are satisfied, but this case does not test such scenarios.  
- **Prerequisite Conflicts:** The evidence does not clarify if components like `Runtime` or `Screen` are strictly required for `Preview`, though their installation precedes it.  

**Caveats:**  
- This sequence is validated for the given conditions but does not guarantee success in all scenarios. Other valid orders may exist if dependencies are explicitly met.  
- The starting stock’s emptiness necessitates all installations, whereas scenarios with pre-existing components might differ.
</trajectory_skill>

<trajectory_skill id="CU11-R12">


### Provisional Skill: Preview Installation Dependency  
**Supported Rules**:  
- **Prerequisite Check**: Installing `preview_ready` requires all dependent components to be installed first. Missing prerequisites (e.g., `layout_ready`, `text_ready`, or others) cause irreversible failure.  
- **Resource Management**: Each installation consumes 1 work unit. Installing unnecessary components (e.g., `glyph_ready`, `font_ready`) may deplete resources, risking failure for subsequent steps.  
- **Independent Reordering**: Legal installations (e.g., `text_ready`, `font_ready`) can be reordered, but dependencies must be resolved before `preview_ready`.  

**Observations**:  
- The trajectory failed at `install_preview` due to a **missing processing prerequisite**, confirmed by the `candidate_void` status.  
- Prior steps installed `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready` (from starting stock), but these may not satisfy `preview_ready`'s dependencies.  
- The failure rules out the possibility of installing `preview_ready` without its prerequisites, even if other components are present.  

**Unresolved Cases**:  
- **Unknown Dependencies**: The exact prerequisites for `preview_ready` are not explicitly stated in the context, leaving alternative explanations (e.g., missing `layout_ready`, `pdf_ready`, or `raster_ready`).  
- **Resource Trade-offs**: Installing non-critical components (e.g., `glyph_ready`) may indirectly affect resource availability for critical steps.  

**Preserved Alternatives**:  
- `preview_ready` might depend on components not installed (e.g., `layout_ready`, `print_ready`).  
- The failure could stem from an unlisted prerequisite (e.g., a legal installation step omitted).  

**Applicability**: This skill applies to workflows requiring `preview_ready`, emphasizing dependency validation before installation.
</trajectory_skill>

<trajectory_skill id="CU11-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness

**Supported Rules:**  
1. **Component Dependencies:** Install `runtime`, `glyph`, `font`, `text`, `raster`, and `print` in sequence to achieve `print_ready`. Each step reduces work units and adds outputs to `available_outputs`.  
2. **Submission Condition:** Submit only when `print_ready` is in `available_outputs` and all prerequisites (e.g., `runtime_ready`, `font_ready`) are installed.  
3. **Independent Reordering:** While the trajectory installs components in a specific order, the rules allow reordering independent installations (e.g., `install_font` could precede `install_glyph`).  

**Established Observations:**  
- The trajectory successfully installs `print_ready` after sequentially installing `runtime`, `glyph`, `font`, `text`, and `raster`.  
- Each installation step was validated (no irreversible failures), and submission was accepted with `print_ready` as the required output.  
- Work units and remaining calls decrease predictably, confirming valid installation attempts.  

**Untested Possibilities:**  
- Could `print_ready` be installed earlier without prerequisites (e.g., skipping `raster` or `text`)? The evidence does not rule this out, as the trajectory’s success does not confirm or deny such alternatives.  
- Might other component orders (e.g., `install_print` before `install_font`) still satisfy the required output? The rules permit independent reordering, but this requires verification.  

**Ruled-Out Cases:**  
- Installing `print_ready` without prior components (e.g., omitting `runtime` or `font`) would void the image, as observed in the common instructions. The trajectory’s success confirms that all listed components were installed correctly.  
- Submitting before `print_ready` is available would fail, as the terminal outcome depends on the required output being present.  

**Alternative Explanations:**  
- The sequence may not be the only valid path; other orders could achieve `print_ready` if all dependencies are met.  
- The success of the trajectory does not confirm universal dependencies (e.g., `raster` may not strictly require `text`).  

This skill emphasizes the necessity of installing all required components in a valid sequence but acknowledges the flexibility of reordering independent installations.
</trajectory_skill>

<trajectory_skill id="CU11-R14">


### Skill: Print Installation Prerequisite Dependency  
**Supported Rules**:  
- **Install only missing components** required for `print_ready` (e.g., `layout_ready`, `text_ready`, or others).  
- **Prerequisites must be met** before installing `print_ready`; missing prerequisites cause irreversible failure.  
- **Independent installations** (e.g., `install_font`, `install_glyph`) can be reordered but must complete before `print_ready`.  

**Observations**:  
- `print_ready` failed due to a **missing processing prerequisite** after installing `layout_ready`, `text_ready`, and others.  
- The available outputs at failure included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready` but **not** `preview_ready`, `export_ready`, or `raster_ready`.  
- The **voided candidate** indicates a prerequisite not met, but the exact missing component is **unresolved** (could be any uninstalled component).  

**Unresolved Cases**:  
- **Untested possibility**: `print_ready` requires `preview_ready` or `export_ready` (not installed in the trajectory).  
- **Evidence rules out**: `print_ready` can be installed without `font_ready` or `glyph_ready` (since they were installed earlier but not critical to the failure).  

**Action Guidance**:  
- Verify dependencies for `print_ready` (e.g., via `inspect`) before attempting installation.  
- Ensure all prerequisite components (e.g., `layout_ready`, `text_ready`, or others) are installed.  
- Avoid installing `print_ready` until all required components are confirmed.  

**Note**: A single trajectory cannot confirm or deny all dependencies; this skill preserves alternative explanations.
</trajectory_skill>

<trajectory_skill id="CU11-R15">


### Provisional Skill: Sequential Component Installation for Raster Readiness  
**Supported Rules:**  
1. **Component Installation Order:** Install components in a sequence that avoids prerequisites conflicts (e.g., `runtime`, `glyph`, `font`, `text`, `raster`). This trajectory succeeded by installing non-conflicting components incrementally, ensuring each step added a new output without voiding the image.  
2. **Resource Management:** Use work units efficiently by prioritizing installations that unlock subsequent steps (e.g., `runtime` enables later components). The example used 6 work units for 5 installations, leaving 6 units unused, suggesting flexibility in resource allocation.  
3. **Submission Timing:** Submit only after all required outputs (`raster_ready`) are achieved. The trajectory confirmed this by submitting after the final installation.  

**Unresolved Cases:**  
- **Alternative Sequences:** The evidence does not rule out other valid installation orders (e.g., installing `raster` earlier if dependencies were met).  
- **Prerequisite Conflicts:** If components had hidden dependencies (e.g., `raster` requiring `layout`), this sequence would fail. However, the trajectory’s success implies no such constraints in this instance.  

**Observations:**  
- The trajectory’s success relied on installing components without overlapping prerequisites.  
- No irreversible failures occurred, confirming the sequence’s validity under the given conditions.  
- The final submission was accepted, validating the completeness of the required output (`raster_ready`).  

**Note:** This skill applies to work orders requiring specific outputs with no explicit dependencies. For cases with unknown dependencies, further inspection (via `inspect`) is recommended before proceeding.
</trajectory_skill>

<trajectory_skill id="CU11-R16">


### Provisional Skill: Sequential Component Installation with Prerequisite Checks  
**Supported Rules:**  
1. **Order Dependency:** Install components in a sequence that satisfies prerequisites. For example, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `raster_ready` were installed incrementally, suggesting dependencies (e.g., `text_ready` may be required for `layout_ready`).  
2. **Prerequisite Validation:** Before installing a component, ensure all its dependencies are present. The failure to install `preview_ready` (due to "missing_processing_prerequisite") indicates an untested possibility: `preview_ready` may require an unstated component (e.g., `screen_ready` or `print_ready`) or a specific order not observed in this case.  
3. **Resource Management:** Track work units and calls. Installing `raster_ready` consumed 5 work units (from 11 to 6), leaving sufficient units for subsequent steps.  

**Observations:**  
- The successful installation of `raster_ready` (step 5) confirms that prior components (`font_ready`, `glyph_ready`, `layout_ready`, `text_ready`, and `runtime_ready`) were valid prerequisites.  
- The failed `preview_ready` installation (step 6) rules out `raster_ready` as the missing prerequisite but leaves unresolved whether `preview_ready` requires an unstated dependency (e.g., `screen_ready` or `print_ready`).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains unidentified. While the trajectory shows `preview_ready` was attempted after `raster_ready`, the failure suggests an unmet dependency not listed in the starting stock or earlier steps.  
- The sequence of installing non-target components (e.g., `font`, `glyph`, `text`, `layout`) may reflect hidden dependencies for the final target (`raster_ready`) or unrelated legal installations.  

**Applicability:**  
This skill applies to work orders requiring multiple component installations with explicit prerequisites. It does not establish a universal rule for all components but highlights the need to validate dependencies before installation.
</trajectory_skill>

<trajectory_skill id="CU11-R17">


### Provisional Skill: Sequential Component Installation with Resource Management  
**Supported Rules:**  
1. **Installation Order:** Components must be installed in a sequence that ensures prerequisites are met before subsequent steps. For example, `runtime_ready` was installed first, followed by `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and finally `screen_ready`. This suggests dependencies where earlier components (e.g., `runtime`) enable later ones (e.g., `screen`).  
2. **Resource Consumption:** Each installation step costs 1 work unit and 1 call. The trajectory used 6 work units (initial 11 → final 5) and 7 calls (initial 13 → final 6). Monitor remaining resources to avoid premature exhaustion.  
3. **Submission Condition:** Submit only when all required outputs (e.g., `screen_ready`) are in `available_outputs`. The trajectory validated this by checking `screen_ready` was present before submission.  

**Unresolved Cases:**  
- **Alternative Sequences:** The observed order may not be the only valid path. For instance, `layout_ready` or `pdf_ready` could potentially be installed later if dependencies allow.  
- **Prerequisite Ambiguity:** The trajectory assumes `screen_ready` depends on prior components (e.g., `layout`, `font`), but no explicit rules define these dependencies. Future tasks may require inspecting `available_outputs` to infer implicit dependencies.  

**Evidence Rules Out:**  
- Installing components out of order (e.g., `screen_ready` before `runtime_ready`) would void the image, as seen in the context's "installation with missing prerequisite" failure.  

**Preserved Alternatives:**  
- If starting_stock includes pre-installed components (e.g., `font_ready`), skip redundant installations.  
- If work units are limited, prioritize critical components (e.g., `runtime`) early to avoid premature failure.  

This skill applies to tasks requiring sequential installation of supplier-locked components, with emphasis on resource tracking and validation of final outputs.
</trajectory_skill>

<trajectory_skill id="CU11-R18">


### Skill: Prerequisite Dependency for Screen Installation  
**Supported Rules**:  
- **Installation Order Matters**: Components with dependencies must be installed in the correct sequence to avoid failures.  
- **Prerequisite Check**: Before installing a component (e.g., `install_screen`), verify that all required prerequisites (e.g., `layout_ready`, `font_ready`, or others) are present in `available_outputs`.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image and ends the order, requiring restart.  

**Observations**:  
- The trajectory failed when attempting `install_screen` due to a `missing_processing_prerequisite` error.  
- At the time of failure, `available_outputs` included `font_ready`, `glyph_ready`, and `runtime_ready` (but not `layout_ready` or others).  
- The starting stock only provided `runtime_ready`, implying other components (e.g., `layout_ready`) were not pre-installed.  

**Unresolved Cases**:  
- **Untested Possibility**: The missing prerequisite could be `layout_ready` or another component (e.g., `text_ready`, `preview_ready`).  
- **Evidence Rules Out**: The failure is not due to `runtime_ready` being absent (it was present).  

**Preserved Alternatives**:  
- The failure might stem from an unlisted dependency (e.g., a hidden prerequisite or a missing intermediate step).  
- The order of installation (e.g., installing `layout` before `screen`) could resolve the issue.  

**Action Guidance**:  
- Inspect `available_outputs` before installing `screen_ready` to ensure all prerequisites are met.  
- Reorder installation steps to address missing dependencies (e.g., install `layout` or other required components first).
</trajectory_skill>

<trajectory_skill id="CU11-R19">


### Provisional Skill: Text Installation Dependency Sequence

**Supported Rules:**  
- To achieve `text_ready`, installing `runtime_ready`, `glyph_ready`, and `font_ready` must precede `text_install` in the observed trajectory.  
- The sequence of installing `runtime`, `glyph`, `font`, and `text` components is valid for completing the task, as evidenced by the successful submission.  
- Independent installations (e.g., `preview`, `layout`, or `export`) are not required for this specific workflow.  

**Applicability:**  
This sequence applies to work orders requiring `text_ready` as the sole output, assuming no additional dependencies are present. It aligns with the observed trajectory where each component’s installation incrementally expanded `available_outputs` toward the final goal.  

**Unresolved Cases:**  
- **Alternative Paths:** Other component orders (e.g., `font` before `glyph`) might also work if dependencies are met, but this example does not test such variations.  
- **Hidden Dependencies:** The trajectory does not confirm whether `text_ready` strictly requires `runtime`, `glyph`, and `font` (e.g., could `text` be installed independently in a different context?).  
- **Component Overlap:** The role of `layout`, `preview`, or `pdf` components remains untested in this instance.  

**Observations Rule Out:**  
- Installing `text` without prior `runtime`, `glyph`, or `font` installations would fail, as the trajectory shows these components were prerequisites in this case.  
- Reordering installations (e.g., skipping `runtime`) would void the image, as per the single-use installation rule.  

**Preserved Alternatives:**  
- The workflow might succeed with fewer components if dependencies are implicitly satisfied (e.g., `font` could be a prerequisite for `text` alone).  
- Work orders with additional outputs (e.g., `pdf_ready`) might require different sequences, but this example does not address such scenarios.  

This skill is provisional and applies only to the observed conditions, avoiding generalization beyond the provided evidence.
</trajectory_skill>

<trajectory_skill id="CU11-R20">


### Skill: Text Installation via Required Chain  
**Supported Rules**:  
1. **Install dependencies in order**: Install `glyph_ready` → `font_ready` → `text_ready` to satisfy the `text_ready` output.  
2. **Submit when complete**: Once `text_ready` is achieved, use `submit_installation` to finalize the order.  
3. **Avoid unnecessary installations**: Installing components beyond the required output (e.g., `screen_ready`) risks voiding the image due to missing prerequisites.  

**Observations**:  
- The trajectory successfully installs `glyph_ready`, `font_ready`, and `text_ready` in sequence, fulfilling the `text_ready` requirement.  
- Attempting to install `screen_ready` after `text_ready` was achieved caused a failure due to an irreversibly voided candidate, demonstrating that non-essential installations disrupt the workflow.  

**Unresolved Cases**:  
- **Untested possibility**: Could installing `screen_ready` or other components be valid in alternative workflows (e.g., if `text_ready` were a prerequisite for them)?  
- **Evidence rules out**: Installing `screen_ready` after `text_ready` is invalid in this context, as it triggers a void without contributing to the required output.  

**Preserved Alternatives**:  
- If `text_ready` depends on additional components (e.g., `layout_ready` or `pdf_ready`), the chain might need reordering.  
- If `screen_ready` is a prerequisite for `text_ready`, the failure could stem from an unmet dependency, but this is not indicated in the evidence.
</trajectory_skill>