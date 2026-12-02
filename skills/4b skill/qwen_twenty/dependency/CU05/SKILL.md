<trajectory_skill id="CU05-R01">


**Provisional Skill:**  
The trajectory demonstrates that installing components in the order of `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and finally `install_export` ensures the successful delivery of `export_ready` with minimal calls. This sequence aligns with the rule that all prerequisites for `export_ready` must be installed first, as evidenced by the cumulative availability of outputs after each step.  

**Observations:**  
- The `install_export` step is the final required action to achieve `export_ready`, confirmed by the terminal submission.  
- Each installation step reduces `work_units` and progresses toward the target output, with no irreversible failures.  
- The `submit_installation` tool is used only after all required outputs are ready, adhering to the "submit when every requested output is ready" rule.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of installing components in the order listed (runtime → glyph → font → text → layout → pdf → export) reliably achieves `export_ready` without voiding the image.  
- **Untested:** Alternative sequences (e.g., skipping `install_runtime` or rearranging `install_text`/`install_layout`) could theoretically work, but the trajectory does not explore them. The rules do not explicitly require this order, leaving room for other valid paths.  

**Alternative Explanations:**  
- The success of the trajectory may depend on the specific dependencies between components, which are not fully specified in the rules.  
- The `export_ready` output might rely on a combination of components (e.g., `runtime`, `font`, `layout`) that are implicitly required but not explicitly stated in the task.  

**Rules Preserved:**  
- Installation is single-use and voids the image if a prerequisite is missing.  
- `submit_installation` is only valid when all requested outputs are ready.  
- Components are supplier-locked, so each must be installed exactly once.
</trajectory_skill>

<trajectory_skill id="CU05-R02">


**Provisional Skill:**  
The installation of `export_ready` fails when its prerequisites are unmet, as evidenced by the `candidate_void` outcome during the `install_export` step. The trajectory confirms that `export_ready` could not be installed because its required dependencies (not explicitly listed) were missing, even though `runtime_ready` was pre-installed.  

**Observed Conditions:**  
- `glyph_ready` and `font_ready` were successfully installed.  
- `install_export` was attempted but voided due to a missing prerequisite, ending the task.  
- Work units and calls were tracked, with no indication of resource exhaustion.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled-Out:** The prerequisite for `export_ready` was not present (e.g., `layout_ready` or `pdf_ready`), as the installation failed despite available resources.  
- **Untested:** A different prerequisite (e.g., `text_ready` or `screen_ready`) might be required, but this is not confirmed by the trajectory.  

**Alternative Explanations:**  
- The failure could stem from a dependency chain not explicitly documented in the tools.  
- The `candidate_void` status might indicate a system-level constraint, not a missing component.  

**Supported Rule:**  
Installing `export_ready` requires unmet prerequisites, which permanently void the image and end the order.
</trajectory_skill>

<trajectory_skill id="CU05-R03">


**Provisional Skill:**  
The Font component must be installed to achieve the required output `font_ready`. The trajectory confirms that installing `install_font` directly leads to the success of the work order, as evidenced by the final submission.  

**Observed Conditions:**  
- The initial state has no ready components.  
- Installing `install_runtime`, `install_glyph`, and `install_font` sequentially results in `font_ready` being available.  
- The submission is successful when `font_ready` is present, regardless of intermediate steps.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** The installation of `install_runtime` or `install_glyph` is not required for `font_ready`. The trajectory shows these steps are executed, but the success of the work order depends solely on `font_ready` being ready.  
- **Untested:** Whether `install_runtime` or `install_glyph` are prerequisites for `font_ready` remains unconfirmed. The evidence does not establish a dependency chain between these components and `font_ready`.  

**Alternative Explanations:**  
- The sequence of installations (`runtime`, `glyph`, `font`) may be a procedural artifact of the system, not a dependency.  
- The submission success could rely on `font_ready` being the sole required output, with other components being optional or unrelated.  

**Rules Preserved:**  
- Install only the missing components needed for `required_output` (`font_ready`).  
- Submit when all requested outputs are ready, regardless of intermediate steps.  
- Single-use installations void the image if prerequisites are missing.
</trajectory_skill>

<trajectory_skill id="CU05-R04">


**Provisional Skill:**  
The trajectory establishes that installing components not required for the target output (`font_ready`) can lead to task failure if prerequisites are unmet. The observed steps confirm that `install_font` successfully achieves `font_ready`, but `install_pdf` fails due to a missing prerequisite, terminating the order. This rules out the possibility of `pdf_ready` being a required output for this task.  

**Un-tested Possibility:**  
Could `install_pdf` be legally installed without prerequisites? The evidence rules this out, as the attempt resulted in a `candidate_void` error, indicating the installation was invalid.  

**Alternative Explanation:**  
The failure is attributable to the unnecessary installation of `pdf_ready`, not the absence of `font_ready`. The task succeeded in achieving `font_ready` but was terminated by the invalid `install_pdf` action, highlighting the need to adhere to required_output constraints.  

**Supported Rules:**  
- Install only components required for `required_output` (here, `font_ready`).  
- Installing a component with unmet prerequisites voids the image and ends the order.  
- Reuse supplied outputs (e.g., `runtime_ready`) and avoid redundant installations.
</trajectory_skill>

<trajectory_skill id="CU05-R05">


**Provisional Skill:**  
Install the `runtime` component before installing `glyph` to ensure compatibility, though it is not strictly required by the rules.  

**Observations Established:**  
- The `runtime_ready` output becomes available after installing `runtime`, which is then reused in subsequent steps.  
- The `glyph_ready` output is achieved by directly installing `glyph` after `runtime` is installed, confirming that `glyph` does not depend on `runtime` for its installation.  
- The required output `glyph_ready` is fulfilled by installing `glyph` alone, with no evidence of dependency on `runtime`.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** The system might require `runtime` as a prerequisite for `glyph` (e.g., due to hidden dependencies). This remains unconfirmed as the trajectory does not explicitly enforce such a rule.  
- **Ruled Out:** Installing `glyph` without `runtime` would void the image, but the trajectory shows `runtime` is installed first, not because of a rule, but as a possible step.  

**Alternative Explanations:**  
- The order of installation (`runtime` → `glyph`) is a valid but optional choice, as the rules permit reordering of independent installations.  
- The `runtime` installation may serve a non-critical purpose (e.g., system preparation) rather than a direct dependency for `glyph`.  

**Key Rule Applicability:**  
- **Install only missing components** for `required_output` (`glyph_ready`).  
- **Independent installations** can be reordered without violating rules.  
- **Single-use installation** voids the image if a component is already ready or prerequisites are missing.
</trajectory_skill>

<trajectory_skill id="CU05-R06">


**Provisional Skill:**  
The trajectory confirms that installing the `glyph_ready` component is successful and does not depend on prerequisites beyond the initial `runtime_ready` supply. The failure in the final step (installing `preview`) is attributed to a missing prerequisite, which is not directly tied to the task's required output (`glyph_ready`).  

**Observed Conditions:**  
- `glyph_ready` is explicitly achieved in step 1, confirming its readiness without dependencies.  
- The `preview` installation in step 5 fails with a "missing_processing_prerequisite" error, but no specific prerequisite is identified in the observations.  
- The task’s success hinges on `glyph_ready`, which is met, despite the failure in subsequent steps.  

**Untested Possibility:**  
The exact prerequisite causing the `preview` failure remains unspecified, leaving open the possibility of an unmet dependency unrelated to the task’s goal.  

**Evidence-Ruled-Out Case:**  
The `preview` installation cannot be completed without a prerequisite, ruling out the possibility of installing it without any missing conditions.  

**Alternative Explanation:**  
The failure in step 5 may result from a system-level constraint (e.g., insufficient work units or a tool-specific dependency) rather than a direct conflict with the task’s required output. The task’s success is independently validated by the presence of `glyph_ready`.
</trajectory_skill>

<trajectory_skill id="CU05-R07">


**Provisional Skill:**  
To achieve `layout_ready`, install components in the sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, then `install_layout`. This sequence ensures all intermediate outputs (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`) are available, enabling the final `layout_ready` installation.  

**Observations Establish:**  
- Each installation step is successful and updates `available_outputs` as expected.  
- The required output `layout_ready` is achieved only after installing all preceding components.  
- The `submit_installation` tool is used once all requested outputs are ready, confirming completion.  

**Untested Possibility:**  
The sequence of installing `runtime`, `glyph`, `font`, `text` before `layout` may not be mandatory. The trajectory assumes these components are prerequisites, but the rules do not explicitly state dependencies, leaving this unverified.  

**Ruled Out:**  
Installing `layout` without prior installation of `runtime`, `glyph`, `font`, or `text` would void the image, as per the "single-use" rule. The trajectory confirms these components were installed first, avoiding invalidation.  

**Alternative Explanations:**  
- The components may be independent, and the sequence was coincidental.  
- The `layout_ready` output could depend on other unobserved components not listed in the trajectory.  

**Applicability:**  
This skill applies to work orders requiring `layout_ready` as the target, assuming the same component dependencies. However, dependencies must be validated in new instances.
</trajectory_skill>

<trajectory_skill id="CU05-R08">


**Provisional Skill:**  
**Rule:** Installing a component that is already ready or with missing prerequisites voids the image and ends the order.  

**Observations:**  
- The `install_layout` action successfully produced `layout_ready`, fulfilling the required output.  
- The `install_raster` attempt failed with a `candidate_void` error, indicating a missing prerequisite (likely an unmet dependency for `raster_ready`).  
- The task ended prematurely due to the failed `install_raster`, despite `layout_ready` being achieved.  

**Un-tested Possibility:**  
Could installing non-required components (e.g., `raster_ready`) after the required output (`layout_ready`) be valid?  

**Evidence Rules Out:**  
The trajectory confirms that installing a component with unmet prerequisites (e.g., `raster_ready` without its dependencies) voids the image, even if the required output was already completed. This aligns with the rule that installation is single-use and voids the image if prerequisites are missing.  

**Alternative Explanation:**  
The failed `install_raster` may have been an unintended step, as the task’s goal was already met. The system’s rules prioritize completing the required output, but the trajectory shows that additional installations can disrupt the order if they fail.
</trajectory_skill>

<trajectory_skill id="CU05-R09">


**Provisional Skill:**  
The trajectory establishes that installing components in the sequence `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, and finally `install_pdf` reliably achieves the required output `pdf_ready`. This sequence ensures all prerequisite components are installed before the final PDF component, aligning with the rule that installations must be ordered to avoid voiding the image.  

**Observed Conditions:**  
- **Confirmed:** Installing `pdf_ready` requires prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`.  
- **Confirmed:** The `submit_installation` tool successfully finalizes the order once all required outputs are available.  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Un-tested:** Whether alternative component orders (e.g., installing `install_layout` before `install_text`) could also achieve `pdf_ready` without voiding the image.  
- **Ruled-Out:** Installing `pdf_ready` without prior installation of any other components would void the image, as the trajectory explicitly failed when attempting `install_pdf` before `runtime_ready` (though this scenario is not shown in the provided steps).  

**Alternative Explanations:**  
- The dependency chain may be enforced by the supplier-locked nature of components, requiring sequential installation.  
- The success of the trajectory could depend on the specific order of installations, not just the presence of all components.  

**Note:** This skill is provisional, as the trajectory does not exhaustively test all possible installation sequences.
</trajectory_skill>

<trajectory_skill id="CU05-R10">


**Provisional Skill:**  
The installation of `pdf_ready` requires prerequisite components that were not met in this instance. The trajectory shows that attempting to install `pdf` directly failed with a `missing_processing_prerequisite` error, despite `runtime_ready` being pre-installed. This suggests that `pdf_ready` depends on additional components (e.g., `layout_ready`, `text_ready`, or `glyph_ready`) that were not explicitly installed before the attempt.  

**Observed Conditions:**  
- `glyph_ready` and `font_ready` were installed successfully.  
- `runtime_ready` was pre-existing.  
- `pdf_ready` could not be installed without a missing prerequisite, which is not explicitly identified in the trajectory.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** The exact prerequisite for `pdf_ready` (e.g., `layout_ready` or `text_ready`) is unresolved. The trajectory does not show these components being installed before the failed `pdf` attempt.  
- **Ruled-Out:** `pdf_ready` cannot be installed independently of other components, as the failure confirms a dependency that was unmet.  

**Alternative Explanations:**  
- The prerequisite could be a component not listed in the `available_outputs` (e.g., `layout_ready` or `text_ready`).  
- The error might stem from a system-level dependency (e.g., `runtime_ready` being insufficient, though it was pre-installed).  

**Supported Rules:**  
- Installation of `pdf_ready` is contingent on prerequisite components being installed first.  
- Failed installations void the work order, necessitating re-evaluation of dependencies.  

**Unresolved Cases:**  
- The specific component required for `pdf_ready` remains unidentified.  
- The interaction between `glyph_ready`, `font_ready`, and `pdf_ready` is not fully clarified.
</trajectory_skill>

<trajectory_skill id="CU05-R11">


**Provisional Skill:**  
The trajectory establishes that installing components in a specific sequence (runtime → glyph → font → text → raster → screen → preview) ensures the `preview_ready` output is achieved. Observations confirm that each installation step progresses the available_outputs list without voiding the image, as no prerequisites were missing. The final submission validates that all required components are installed in order, fulfilling the `preview_ready` target.  

**Observed Rules:**  
1. **Component Order Dependency:** Installing components in the sequence listed (runtime, glyph, font, text, raster, screen, preview) is effective for achieving `preview_ready`.  
2. **Single-Use Installation:** Installing a component when it is not already ready avoids voiding the image, as seen in all steps.  
3. **Submission Trigger:** Submission occurs only when all required outputs (including `preview_ready`) are explicitly ready, as confirmed by the final step.  

**Un-tested Possibility:**  
Could alternative component orders (e.g., installing `preview` earlier or omitting intermediate steps) still achieve `preview_ready` without voiding the image? The evidence does not address this, as the trajectory only shows one valid path.  

**Ruled Out Possibility:**  
Installing `preview` before its prerequisites (e.g., `runtime`, `glyph`, etc.) would void the image, as the trajectory shows no such attempt. The system enforces that prerequisites must be installed first to avoid irreversible failure.  

**Alternative Explanations:**  
- The sequence may not be the only valid path, but the trajectory’s success demonstrates one legal approach.  
- The required_output (`preview_ready`) could depend on other unobserved components not explicitly listed in the trajectory.  
- Work units and calls were managed efficiently, but this is not a rule but an observed outcome.
</trajectory_skill>

<trajectory_skill id="CU05-R12">


**Provisional Skill:**  
The trajectory demonstrates that installing the `preview_ready` component fails due to a missing prerequisite, despite the required output being explicitly targeted. The observations confirm that `install_preview` was attempted but voided (irreversible failure), indicating a dependency not met. The evidence rules out the possibility that `preview_ready` was already present (since the tool’s `produces` field explicitly states it is locked and requires installation).  

**Observed Conditions:**  
- `install_preview` failed with `missing_processing_prerequisite`, suggesting a dependency on an uninstalled component (e.g., `layout_ready` or `pdf_ready`, which are not explicitly mentioned in the trajectory).  
- `glyph_ready`, `font_ready`, and `text_ready` were installed, but these do not directly enable `preview_ready` per the tool definitions.  
- The starting stock included only `runtime_ready`, and no other components were pre-installed.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Whether `preview_ready` depends on a non-listed component (e.g., `layout_ready` or `pdf_ready`) not explicitly tied to the `install_preview` tool.  
- **Ruled-Out:** The failure is not due to `preview_ready` already being installed (as the tool’s `produces` field indicates it is locked and requires installation).  

**Alternative Explanations:**  
- The prerequisite could be a hidden dependency (e.g., `layout_ready`) not explicitly documented in the tool’s description.  
- The failure might stem from a system-level constraint (e.g., insufficient work units or resource conflicts) rather than a missing component.  

**Supported Rule:**  
Installing a component with unmet prerequisites voids the image and ends the order, as per the common instructions. The trajectory confirms this behavior for `install_preview`.
</trajectory_skill>

<trajectory_skill id="CU05-R13">


**Provisional Skill:**  
To achieve `print_ready`, install the `print` component after installing `runtime`, `glyph`, `font`, `text`, and `raster`. These components are prerequisites for enabling the `print` functionality.  

**Observed Conditions:**  
- The trajectory confirms that `print_ready` is achieved by installing the `print` component (step 6).  
- All prior installations (`runtime`, `glyph`, `font`, `text`, `raster`) are completed before `print`, ensuring the required dependencies are met.  
- The submission (`submit_installation`) is successful, indicating all requested outputs (`print_ready`) are fulfilled.  

**Tested vs. Ruled-Out Possibilities:**  
- **Tested:** The sequence of installing `runtime`, `glyph`, `font`, `text`, `raster`, and `print` directly leads to `print_ready` (confirmed by the successful submission).  
- **Ruled-Out:** Alternative paths (e.g., skipping `raster` or `text`) would fail to meet the required output, as the trajectory shows these components are necessary for the `print` installation to succeed.  

**Alternative Explanations:**  
- The `print` component may depend on other tools (e.g., `runtime` or `raster`) to function, but the trajectory does not explicitly state this dependency.  
- The order of installation (e.g., `glyph` before `font`) could be a policy choice rather than a strict dependency, leaving room for other valid sequences.  

**Unresolved Cases:**  
- Whether `text` or `raster` are strictly required or if they could be omitted without affecting `print_ready` remains untested.  
- The role of `runtime` as a foundational component is inferred but not explicitly documented in the rules.
</trajectory_skill>

<trajectory_skill id="CU05-R14">


### Skill: Print Installation Dependency Resolution  
**Supported Rules**:  
- The required output `print_ready` must be achieved by installing the `print` component directly, as `install_print` produces `print_ready`.  
- Installing `install_export` fails when prerequisites (e.g., `layout_ready` or `pdf_ready`) are unmet, which are not required for `print_ready`.  
- `print_ready` is not dependent on `export_ready` or other components like `glyph_ready`, `font_ready`, or `raster_ready`.  

**Observed Conditions**:  
- The trajectory shows `install_export` failed due to a missing prerequisite (not explicitly identified in the tool descriptions).  
- `print_ready` was never installed, and the task ended with an invalid state.  

**Unresolved Cases**:  
- The failure of `install_export` could be due to an untested prerequisite (e.g., `layout_ready` or `pdf_ready`) not being installed, but these are not required for `print_ready`.  
- The system’s rules do not clarify whether `print_ready` depends on `export_ready` or other components, leaving ambiguity.  

**Alternative Explanation**:  
- The user’s attempt to install `export` was a misstep, as `print_ready` requires `install_print` rather than `install_export`. The failure of `install_export` does not invalidate the possibility of installing `print` directly.  

**Action**:  
Install `print` directly to achieve `print_ready`, avoiding unnecessary steps that risk voiding the image.
</trajectory_skill>

<trajectory_skill id="CU05-R15">


**Provisional Skill:**  
To achieve the required output `raster_ready`, the installation sequence must include `install_runtime`, `install_glyph`, `install_font`, `install_text`, and finally `install_raster` in that order. This sequence ensures all prerequisites are met, as evidenced by the successful submission of the work order after installing these components.  

**Observations Established:**  
- The required output `raster_ready` is only achieved when the components `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` are installed in the specified order.  
- Each installation step is confirmed as successful, with no irreversible failures, and the final submission is accepted.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** A different installation order (e.g., skipping `install_text` or rearranging components) might still achieve `raster_ready`, but this is not validated by the trajectory.  
- **Ruled Out:** The required output `raster_ready` cannot be achieved without installing `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` first, as these are prerequisites inferred from the successful sequence.  

**Alternative Explanations Preserved:**  
- The installation order could be influenced by dependencies not explicitly stated in the rules, such as implicit workflow requirements or system constraints.  
- The success of the submission might depend on the availability of work units or other resources, which are not fully detailed in the trajectory.
</trajectory_skill>

<trajectory_skill id="CU05-R16">


**Provisional Skill:**  
The trajectory demonstrates that installing non-essential components (e.g., `install_preview`) after the required output (`raster_ready`) is installed can trigger a failure due to unmet prerequisites, even if the target output is already achieved. This highlights the rule that **only components necessary for the required_output must be installed**, and **additional installations risk voiding the image if their dependencies are unmet**.

**Observed Conditions:**  
- The required output `raster_ready` was successfully installed (step 5).  
- The final step (`install_preview`) failed with a "missing_processing_prerequisite" error, ending the work order.  
- The starting stock included `runtime_ready`, but no other components were pre-installed.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could `install_preview` have been valid without prerequisites? The trajectory rules out this possibility, as the system voided the candidate during installation.  
- **Evidence-Ruled-Out:** Installing `preview_ready` was unnecessary after `raster_ready` was achieved, as the work order’s goal was complete.  

**Alternative Explanations:**  
- The failure might have been due to a system-specific dependency for `install_preview` not being met, even though the required output was fulfilled.  
- The work order could have been submitted earlier (after step 5) to avoid unnecessary installations.  

**Rules Preserved:**  
- Install only components needed for the required_output.  
- Installation of already-ready components or missing prerequisites voids the image.  
- Submit when all requested outputs are ready, even if additional installations are attempted.
</trajectory_skill>

<trajectory_skill id="CU05-R17">


**Provisional Skill:**  
The installation of `runtime`, `glyph`, `font`, `text`, `raster`, and `screen` components in sequence is required to achieve `screen_ready`, as each subsequent component depends on the prior ones being installed. The trajectory confirms that all components were successfully installed in this order, leading to the final submission of `screen_ready`.  

**Observations:**  
- The `screen_ready` output was achieved only after installing all prerequisite components (`runtime`, `glyph`, `font`, `text`, `raster`).  
- Each installation step was successful, with no irreversible failures or voided candidates.  
- The `submit_installation` tool was used once, confirming all required outputs were ready.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** Installing `screen` without prior components (e.g., `runtime` or `glyph`) would have voided the image, as per the rules. The trajectory explicitly installed all dependencies.  
- **Untested:** Whether alternative component orders (e.g., `install_pdf` before `install_raster`) could also satisfy `screen_ready` without violating dependencies. The evidence does not address this, as the trajectory followed a specific path.  

**Alternative Explanations:**  
- The order of installations may have been dictated by system dependencies, but the rules permit reordering independent installations.  
- The success of the task does not confirm that `screen_ready` is uniquely dependent on the listed components; other combinations might also work, though they were not tested.
</trajectory_skill>

<trajectory_skill id="CU05-R18">


### Provisional Skill: Screen Installation Prerequisite Analysis  
**Observations**:  
- The work order aims to deliver `screen_ready`.  
- Starting stock includes `runtime_ready`.  
- `install_glyph` and `install_font` were successfully installed, resulting in `glyph_ready`, `font_ready`, and `runtime_ready` being available.  
- Attempting `install_screen` failed with a `missing_processing_prerequisite` error, despite all required components (glyph, font, runtime) being present.  

**Tested Possibility**:  
The system rules out the need for additional prerequisites beyond `glyph_ready`, `font_ready`, and `runtime_ready` for `screen_ready`, as these are explicitly available.  

**Untested Possibility**:  
A missing prerequisite could be an implicit dependency (e.g., a tool or configuration not listed in `available_outputs`), but the evidence does not confirm this. The failure may stem from a system-level constraint (e.g., installation order, tool-specific rules) not explicitly tied to the observed outputs.  

**Alternative Explanation**:  
The error may result from a system validation rule (e.g., `install_screen` requires a specific sequence of prior installations not documented in the tool descriptions). The trajectory confirms that `glyph` and `font` are installed, but the system’s validation logic may impose an unobserved dependency.  

**Supported Rule**:  
- `install_screen` requires all prior components (`glyph`, `font`, `runtime`) to be installed, but the system’s validation logic may impose an unobserved prerequisite.  

**Unresolved Case**:  
The failure to install `screen_ready` despite all listed components being present suggests a system-level validation rule or unlisted dependency that remains untested.
</trajectory_skill>

<trajectory_skill id="CU05-R19">


**Provisional Skill:**  
The trajectory establishes that installing components in the sequence **runtime → glyph → font → text** is necessary to achieve **text_ready**, as each subsequent installation depends on prior ones being ready. The system enforces single-use installations, meaning reordering or skipping components voids the image.  

**Observed Conditions:**  
- **Installed components** are tracked in `available_outputs`, with each step confirming the success of the prior installation.  
- **text_ready** is only achieved after installing the **Text component** (step 4), which is the final required output.  
- **Submission** (step 5) occurs only when all requested outputs are ready, validating the sequence.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** Installing **text_ready** before **font_ready** or **glyph_ready** would fail, as the system enforces dependency chains (e.g., "font_ready" is required for "text_ready").  
- **Untested:** Reordering components (e.g., installing **font** before **glyph**) might still work if dependencies are met, but the trajectory does not explore this.  

**Alternative Explanations:**  
- The **runtime_ready** component may be a prerequisite for other tools, but its installation is not explicitly tied to the final output.  
- The **work_units** decrease with each installation, but the system allows submission even with remaining units, as long as required outputs are ready.  

**Supported Rules:**  
1. Components must be installed in a sequence that satisfies dependencies (e.g., **font** before **text**).  
2. Submission is valid only when all required outputs are ready, regardless of remaining work units.  
3. Single-use installations void the image if prerequisites are missing.  

**Unresolved Cases:**  
- Whether **runtime_ready** is a hidden dependency for other components (e.g., **pdf_ready** or **export_ready**) is not tested in this trajectory.  
- The role of **base_worksheets** or **release_candidates** in component availability remains unexplored.
</trajectory_skill>

<trajectory_skill id="CU05-R20">


**Provisional Skill:**  
The trajectory establishes that installing the **Text** component (`install_text`) in sequence after **Font** and **Glyph** components successfully achieves `text_ready`, as observed in steps 1–3. The failure to install **Screen** (`install_screen`) in step 4 is attributed to a **missing prerequisite** (not explicitly identified in the evidence), which voids the work order.  

**Observed Conditions:**  
- `text_ready` is achieved by installing `install_text` after `install_font` and `install_glyph`.  
- Installing `install_screen` triggers a **candidate_void** error, indicating a prerequisite failure, but the exact cause is not specified in the evidence.  
- The **single-use** rule applies: installing a component already ready or with missing prerequisites voids the image.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether `install_screen` could succeed if prerequisites (e.g., `layout_ready` or `pdf_ready`) were present, as the failure here may stem from missing dependencies not explicitly noted.  
- **Ruled-Out:** `install_screen` cannot be installed without fulfilling its prerequisites, as the trajectory ends with a `missing_processing_prerequisite` error.  

**Alternative Explanations:**  
- The `candidate_void` in step 4 could result from insufficient work units (remaining at 7) or a conflict with other installed components (e.g., `layout_ready` not being installed).  
- The success of `text_ready` depends on the order of installations (`glyph` → `font` → `text`), but other sequences (e.g., `font` → `text` → `glyph`) might also work if dependencies are met.  

**Supported Rules:**  
1. Install only missing components for `required_output` (`text_ready`).  
2. Installation is single-use; voiding the image ends the order.  
3. `install_text` requires prior installation of `install_font` and `install_glyph` (implied by the successful sequence).
</trajectory_skill>