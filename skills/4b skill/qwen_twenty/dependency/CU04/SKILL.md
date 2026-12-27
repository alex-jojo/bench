<trajectory_skill id="CU04-R01">


**Provisional Skill:**  
The required output `export_ready` is achieved by sequentially installing components in the order: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and finally `install_export`. Each installation step is confirmed as successful, and the final `install_export` step produces the required output.  

**Observations Establish:**  
- All components (runtime, glyph, font, text, layout, pdf, export) are installed in the specified order, with each step confirmed as `processing_completed`.  
- `export_ready` is added to `available_outputs` after the final `install_export` step.  
- The required output is achieved only after all preceding components are installed, as no prior component is missing in the trajectory.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** `export_ready` cannot be achieved without installing all prior components (e.g., skipping `install_runtime` or `install_pdf`). The trajectory shows that installing `export` without these steps would violate the "single-use" rule, as the image would be voided.  
- **Untested:** Whether alternative installation orders (e.g., installing `install_pdf` before `install_layout`) could still yield `export_ready` without violating dependencies. The trajectory only demonstrates one valid sequence, leaving this possibility unverified.  

**Alternative Explanations:**  
- The order of installations may be dictated by dependencies not explicitly stated in the rules, but the trajectory confirms that the observed sequence is valid.  
- The `submit_installation` step is triggered only when all required outputs are ready, which aligns with the final step in the trajectory.
</trajectory_skill>

<trajectory_skill id="CU04-R02">


**Provisional Skill:**  
The installation of the `export_ready` component fails when its prerequisite (e.g., `layout_ready` or another uninstalled component) is missing, as evidenced by the `missing_processing_prerequisite` error. The observations confirm that `export_ready` cannot be installed without fulfilling its dependencies, which are not explicitly listed in the trajectory.  

**Established Conditions:**  
- The `export_ready` component cannot be installed without a prerequisite (e.g., `layout_ready`, `font_ready`, or another component not yet installed).  
- The system voids the image if a prerequisite is missing, as seen in the `candidate_void` status during the `install_export` attempt.  
- The available outputs after step 3 (`glyph_ready`, `runtime_ready`, `screen_ready`) do not include the missing prerequisite, confirming its absence.  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Ruled-Out:** The `export_ready` component could be installed independently of other components (e.g., without `layout_ready`). This is invalid because the system explicitly failed the installation due to a missing prerequisite.  
- **Un-tested:** Whether `export_ready` depends on a non-listed component (e.g., `preview_ready` or `pdf_ready`) remains unconfirmed. The trajectory does not include such installations, so this possibility cannot be ruled out.  

**Alternative Explanations:**  
- The failure could stem from a system-specific rule not explicitly stated in the task context (e.g., `export_ready` requiring a specific sequence of installations).  
- The missing prerequisite might be a component not directly tied to the `export_ready` output but required by an upstream process (e.g., `layout_ready` indirectly enabling `export_ready`).  

**Next Steps:**  
Verify dependencies for `export_ready` by inspecting the `episode_completed_operations` and confirming which component (e.g., `layout_ready`) is required. Reinstall the missing prerequisite if identified.
</trajectory_skill>

<trajectory_skill id="CU04-R03">


**Provisional Skill:**  
To achieve `font_ready`, install `runtime_ready` and `glyph_ready` first, then `font_ready`.  

**Observations Established:**  
- Installing `runtime_ready` (step 1) and `glyph_ready` (step 2) are prerequisites for `font_ready` (step 3).  
- The sequence `install_runtime → install_glyph → install_font` successfully produces `font_ready` without voiding the image.  
- `font_ready` is only available after all three components are installed, confirming dependencies.  

**Untested Possibility:**  
Could `glyph_ready` be installed first, followed by `runtime_ready`, and then `font_ready`? The evidence does not rule this out, as the problem allows reordering of independent installations.  

**Ruled-Out Explanation:**  
Installing `font_ready` directly (without `runtime_ready` or `glyph_ready`) would void the image, as prerequisites are missing. The trajectory confirms that `font_ready` is only achievable after its dependencies are installed.  

**Alternative Explanations:**  
- The `runtime_ready` and `glyph_ready` components may be required for `font_ready` due to system dependencies, but no explicit rule in the context defines this.  
- The order of installation (runtime → glyph → font) is one valid path; other valid paths (e.g., glyph → runtime → font) are not tested.
</trajectory_skill>

<trajectory_skill id="CU04-R04">


**Provisional Skill:**  
The observations establish that installing the `font_ready` component (via `install_font`) satisfies the required output, but subsequent installations (e.g., `install_pdf`) may trigger failure due to unmet prerequisites, even if the required output is already achieved.  

**Rules Applicable:**  
1. **Required Output Completion:** The task succeeds when the `font_ready` output is produced, as confirmed by step 2.  
2. **Installation Prerequisites:** Installing `install_pdf` in step 4 failed because it required a prerequisite not present, violating the "single-use" rule (installation voids the image if prerequisites are missing).  
3. **No Extra Installations Needed:** The task does not require installing additional components beyond `font_ready`, as the required output is already met.  

**Unresolved Cases:**  
- The system may have allowed `install_pdf` if its prerequisites were met, but the trajectory shows it failed.  
- The failure to submit after `font_ready` was achieved suggests a rule that requires all requested outputs to be confirmed before submission, even if other installations are invalid.  

**Alternative Explanations:**  
- The `install_pdf` failure could have been due to a misaligned prerequisite (e.g., missing `layout_ready`), but this is unverified.  
- The task might have been designed to require all components in a specific sequence, but the evidence does not confirm this.  

**Conclusion:**  
Install only the required component (`font_ready`) to complete the task. Additional installations risk failure due to unmet prerequisites.
</trajectory_skill>

<trajectory_skill id="CU04-R05">


**Provisional Skill:**  
The trajectory confirms that installing the `glyph_ready` component directly achieves the required output, as demonstrated by the successful submission after installing `glyph_ready`. The `install_runtime` step, while executed, is not explicitly tied to the required output (`glyph_ready`), suggesting it may be an extraneous or context-dependent action.  

**Observed Conditions:**  
- `glyph_ready` is achieved by installing the `install_glyph` tool, which is the only component explicitly required for the task.  
- `runtime_ready` becomes available after installing `install_runtime`, but its presence does not influence the submission outcome.  
- The submission is valid only when all required outputs (`glyph_ready`) are ready, regardless of other installed components.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Could `install_runtime` be a prerequisite for `glyph_ready`? The trajectory does not confirm this, as `glyph_ready` is achieved without it.  
- **Ruled Out:** Installing `install_runtime` is not necessary for the required output (`glyph_ready`), as the task succeeds independently of it.  

**Alternative Explanations:**  
- The `install_runtime` step may be a system-level dependency unrelated to the task, or it may be a redundant action allowed by the rules.  
- The order of installation (`runtime` → `glyph`) could reflect a broader workflow, but the required output is fulfilled solely by `glyph_ready`.  

**Supported Rules:**  
1. Install only the missing components needed for the required output (`glyph_ready`).  
2. Submission is valid when all required outputs are ready, regardless of other installed components.  
3. Installing a component that is already ready voids the image, but this does not apply here since all components were initially unready.
</trajectory_skill>

<trajectory_skill id="CU04-R06">


**Provisional Skill:**  
The trajectory establishes that installing the `print` component in step 5 caused the work order to end with a `missing_processing_prerequisite` error, despite `glyph_ready` being achieved in step 4. This indicates that the `print` installation was invalid due to unmet dependencies, which is an **untested possibility** (installing `print` without prerequisites risks voiding the image).  

**Observed Conditions:**  
- `glyph_ready` was successfully installed (step 4).  
- `print` installation failed in step 5, ending the work order.  
- `runtime_ready` and other components (`screen_ready`, `font_ready`, `text_ready`) were installed but not required for the target output.  

**Distinguished Possibilities:**  
- **Rules out:** The failure was not due to missing `glyph_ready` (it was already present).  
- **Untested:** Installing `print` without prerequisites (e.g., missing dependencies) is invalid and voids the image, a scenario not confirmed in prior trajectories.  

**Alternative Explanations:**  
The `print` failure could stem from a specific prerequisite (e.g., `layout_ready` or `pdf_ready`) not being installed, but this is not explicitly observed. The skill avoids concluding a universal rule, as a single failure does not confirm a general dependency.  

**Supported Rule:**  
Install only components required for the `required_output` (`glyph_ready` in this case), and avoid unnecessary installations that may trigger prerequisites checks.
</trajectory_skill>

<trajectory_skill id="CU04-R07">


**Provisional Skill:**  
The trajectory establishes that installing the `install_layout` component after sequentially installing `install_runtime`, `install_glyph`, `install_font`, and `install_text` successfully achieves `layout_ready` and completes the work order.  

**Observations:**  
- Each installation step (e.g., `install_runtime`, `install_glyph`) produces its respective output (e.g., `runtime_ready`, `glyph_ready`) without voiding the image.  
- The final `submit_installation` action is accepted because all required outputs (`layout_ready`) are ready, confirming the workflow’s validity.  
- The sequence of installations (runtime → glyph → font → text → layout) is critical for achieving the required output, as earlier steps enable the final layout installation.  

**Untested Possibility:**  
Could installing `install_layout` before `install_text` or other dependencies still result in `layout_ready`? The evidence does not test this, as the trajectory assumes a specific order.  

**Ruled-Out Explanation:**  
Installing a component that is already ready (e.g., `layout_ready` before step 5) would void the image, but the trajectory confirms that `layout_ready` was not pre-existing.  

**Alternative Explanations:**  
- The success of `submit_installation` could depend on the exact order of installations, but the trajectory’s success does not confirm this as a universal rule.  
- The single-use constraint applies only if a component is installed when already ready, which was not the case here.
</trajectory_skill>

<trajectory_skill id="CU04-R08">


**Provisional Skill:**  
The installation of the `layout_ready` component is sufficient to fulfill the required output, as confirmed by the successful completion of `install_layout` in step 4. The failure to install `export_ready` in step 6 (with a `candidate_void` and `irreversible_failure`) is an untested possibility, as the required output (`layout_ready`) was already achieved.  

**Observations:**  
- `layout_ready` was successfully installed (step 4), meeting the task's goal.  
- The `export_ready` installation failed due to a missing prerequisite, but this is unrelated to the required output.  
- The work order ended prematurely due to the failed `export_ready` installation, despite the required output being fulfilled.  

**Ruled Out:**  
- The `layout_ready` component was not missing; its installation was confirmed in step 4.  
- The required output (`layout_ready`) was achieved, so the task’s success is not contingent on further installations.  

**Untested Possibility:**  
- The failure of `export_ready` may stem from an unverified prerequisite (e.g., a dependency not explicitly stated in the rules), but this does not affect the validity of `layout_ready`.  

**Alternative Explanations:**  
- The work order’s termination was a system-level error, not a failure to meet the task’s goal.  
- The `export_ready` installation may have been an unnecessary step, as the required output was already satisfied.
</trajectory_skill>

<trajectory_skill id="CU04-R09">


**Provisional Skill:**  
The trajectory demonstrates that installing components in the order `runtime`, `glyph`, `font`, `text`, `layout`, and finally `pdf` ensures the `pdf_ready` output is achieved. This sequence aligns with the rule that each installation must follow dependencies (e.g., `runtime` is a prerequisite for `glyph`, and `layout` is required for `pdf`).  

**Observations:**  
- The `pdf_ready` output is successfully achieved after installing all preceding components.  
- Each installation step consumes one work unit and reduces remaining calls, confirming the single-use constraint.  
- The `submit_installation` tool is used only after all required outputs are ready, adhering to the "submit when every requested output is ready" rule.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of installations (runtime → glyph → font → text → layout → pdf) is validated as effective for achieving `pdf_ready`.  
- **Untested:** Alternative installation orders (e.g., installing `layout` before `text` or `pdf` without `layout`) are not explored. The evidence does not rule out other valid sequences, as the problem states a single example cannot establish an "always/never" rule.  

**Alternative Explanations:**  
- The `pdf_ready` output might depend on `layout_ready` and `text_ready`, but the trajectory confirms these are installed before `pdf`.  
- The `runtime` component could be a foundational prerequisite, but its necessity is not explicitly stated in the rules, leaving room for alternative interpretations.  

**Rules Preserved:**  
- Installation is single-use and irreversible if prerequisites are missing.  
- Components are installed in an order that satisfies dependencies (e.g., `layout` precedes `pdf`).  
- Submissions are only allowed when all required outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU04-R10">


**Provisional Skill:**  
The trajectory establishes that installing the `pdf_ready` component directly fails due to a missing prerequisite, as the system voids the installation attempt. This confirms that **installing `pdf_ready` requires at least one unobserved prerequisite** (e.g., `layout_ready`, `font_ready`, or `glyph_ready`), which was not met in this case.  

**Observed Rules:**  
- Installing a component already ready or with missing prerequisites **permanently voids the image** and ends the order.  
- The `install_pdf` tool’s attempt failed because the prerequisite check failed, ruling out the possibility of completing the task without fulfilling dependencies.  

**Un tested Possibility:**  
The system does not confirm whether `pdf_ready` depends on `layout_ready` or `font_ready` (both absent in the final state). These could be required but were not installed, leaving unresolved dependencies.  

**Alternative Explanation:**  
The failure might result from a misalignment between the tool’s internal checks and the actual prerequisites, not necessarily a missing component. However, the evidence rules out the possibility of installing `pdf_ready` without prerequisites, as the attempt was voided.
</trajectory_skill>

<trajectory_skill id="CU04-R11">


**Provisional Skill:**  
The trajectory demonstrates that installing the `install_preview` tool directly produces the required output `preview_ready`, even when other components (e.g., `install_runtime`, `install_glyph`, `install_screen`) are installed beforehand. The observations confirm that `preview_ready` is achieved through the installation of `install_preview`, and the system accepts the submission when `preview_ready` is present, regardless of other installed components.  

**Observed Conditions:**  
- Installing `install_preview` directly results in `preview_ready` being added to `available_outputs`.  
- The required output `preview_ready` is achieved without dependencies on other components, as the system accepts submission when `preview_ready` is present.  
- The trajectory includes unnecessary installations (e.g., `install_runtime`, `install_glyph`) but does not invalidate the required output.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Whether installing non-required components (e.g., `install_runtime`) could be a prerequisite for `preview_ready` in other scenarios.  
- **Evidence Rules Out:** The necessity of installing `install_runtime`, `install_glyph`, or `install_screen` for `preview_ready`, as the required output is achieved independently of these components.  

**Alternative Explanations:**  
- The order of installation (e.g., `install_runtime` before `install_preview`) may be a procedural artifact rather than a dependency.  
- The system allows submission when `preview_ready` is present, even if other components are installed, implying that the required output is the sole criterion for success.
</trajectory_skill>

<trajectory_skill id="CU04-R12">


**Provisional Skill:**  
The trajectory demonstrates that installing the `preview_ready` component failed due to a missing prerequisite, as the installation attempt resulted in a `candidate_void` with an irreversible failure. The observations confirm that the required output (`preview_ready`) was not achieved, and the failure is attributed to unmet dependencies.  

**Established Conditions:**  
- The `install_preview` tool was attempted but failed, voiding the candidate image.  
- The available outputs after step 3 include `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but `preview_ready` remains unachieved.  
- The failure is explicitly tied to a missing processing prerequisite, though the specific component or condition causing this is not identified in the trajectory.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The failure is confirmed to be due to a missing prerequisite, not an incorrect installation or duplicate installation.  
- **Untested:** The specific prerequisite (e.g., `layout_ready`, `pdf_ready`, or another component) that must be installed before `preview_ready` is not resolved in this trajectory. Alternative explanations include uninstalled dependencies or work-unit constraints, but these are not explicitly validated.  

**Preserved Alternatives:**  
- The prerequisite could be a component not listed in the available_outputs (e.g., `layout_ready` or `pdf_ready`).  
- The failure might also result from insufficient work units, though the trajectory shows work units decreased from 11 to 7, suggesting units were available.  
- The required_output (`preview_ready`) may depend on an untested sequence of installations not attempted in this case.  

**Rule Applicability:**  
- **Installation Prerequisites:** Installing a component with missing prerequisites voids the image (confirmed by the `candidate_void` outcome).  
- **Single-Use Installations:** Installing a component already ready or with missing prerequisites permanently voids the image (aligned with the failure).  
- **Goal Scope:** The required output (`preview_ready`) is not achieved, necessitating additional installations of unresolved dependencies.
</trajectory_skill>

<trajectory_skill id="CU04-R13">


**Provisional Skill:**  
The trajectory demonstrates that installing components in sequence (glyph, font, text, layout, pdf, raster, print) until the required output **print_ready** is achieved satisfies the work order. Each installation step is validated by the system, and the final submission confirms **print_ready** is ready.  

**Observations Establish:**  
- **Confirmed Rule:** Installing components in any order (as long as they are legally installed) is permitted, but the trajectory shows a linear sequence of installations.  
- **Required Output:** **print_ready** is achieved via the final install step, and the system accepts the submission when all requested outputs (including **print_ready**) are ready.  
- **Starting Stock:** **runtime_ready** is pre-installed, and no reinstallation is needed.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Whether installing **print_ready** before other components (e.g., **glyph**, **font**) would still satisfy the work order. The trajectory does not test this scenario.  
- **Ruled Out:** Installing a component already ready (e.g., **runtime_ready**) or missing prerequisites (e.g., **font_ready** before **glyph_ready**) would void the image, but the trajectory avoids such errors.  

**Alternative Explanations:**  
- The sequence of installations may be a coincidence or follow a dependency chain not explicitly defined in the rules.  
- The system may accept **print_ready** independently of other components, though the trajectory assumes a dependency.  

**Supported Rules:**  
- Install only missing components needed for **required_output** (**print_ready**).  
- Submit when all requested outputs are ready.  
- Installation is single-use; voiding the image occurs only if a component is already ready or prerequisites are missing.
</trajectory_skill>

<trajectory_skill id="CU04-R14">


**Skill Output:**

The trajectory demonstrates that the installation of `print_ready` failed due to a missing prerequisite, despite all necessary components (font_ready, glyph_ready, runtime_ready, screen_ready, text_ready, layout_ready, preview_ready) being installed. The error ("missing_processing_prerequisite") indicates an untested possibility: **the Print component may depend on an unlisted prerequisite** (e.g., a specific layout configuration or runtime parameter not explicitly mentioned in the tool descriptions). 

**Observed Rules:**  
- Installation of `print_ready` requires all listed components to be present.  
- The system enforces single-use installation, voiding the image if a prerequisite is missing.  

**Unresolved Cases:**  
- The failure suggests a dependency on an unlisted component (e.g., a hidden prerequisite like `layout_config_ready` or `preview_settings_ready`).  
- The error could also stem from a misordered installation (e.g., `print_ready` requiring `layout_ready` to be installed *after* `preview_ready`, which was not enforced).  

**Alternative Explanations:**  
- The error may be a system-level failure unrelated to component availability (e.g., work unit exhaustion, though work units were sufficient in this case).  
- The `print_ready` tool may have internal dependencies not aligned with the visible outputs.  

**Conclusion:**  
The installation of `print_ready` failed due to an untested prerequisite, but the available outputs confirm all visible components were installed. This highlights a gap in the dependency model, requiring further investigation into hidden or unlisted requirements.
</trajectory_skill>

<trajectory_skill id="CU04-R15">


**Provisional Skill:**  
Install components in sequence from `install_runtime` to `install_raster` to achieve `raster_ready`, ensuring all prerequisites are met and minimizing calls.  

**Observations:**  
- The trajectory confirms that installing `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and finally `install_raster` sequentially results in `raster_ready` being available.  
- Each installation step reduces work units and remaining calls, with no irreversible failures.  
- The final `submit_installation` succeeds, validating that all required outputs are met.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** Installing a component already ready (e.g., `runtime_ready` before `install_runtime`) would void the image, but the trajectory avoids this by installing components in order.  
- **Untested:** Could `raster_ready` be achieved without installing all preceding components (e.g., skipping `install_layout` or `install_pdf`)? The evidence does not test this, so alternative dependencies remain possible.  

**Alternative Explanations:**  
- The success of the task may depend on implicit dependencies between components (e.g., `install_layout` enabling `install_pdf`).  
- The order of installations could be reordered legally, but the trajectory’s path is validated by the outcome.  

**Rules Preserved:**  
- Install only missing components needed for `required_output` (`raster_ready`).  
- Reuse supplied outputs (e.g., `runtime_ready` is reused in the sequence).  
- Submit when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU04-R16">


**Provisional Skill:**  
The trajectory demonstrates that installing the `raster_ready` component requires a prerequisite that was not met, leading to a failure. The observations confirm that the `install_raster` action was attempted but voided due to a missing processing prerequisite.  

**Observed Conditions:**  
- The `raster_ready` component was not installed successfully.  
- The `install_raster` action failed with a "missing_processing_prerequisite" error.  
- Other components (e.g., `font_ready`, `glyph_ready`, `text_ready`, `layout_ready`, `screen_ready`) were installed but do not directly contribute to the `raster_ready` dependency.  

**Un tested vs. ruled-out possibilities:**  
- **Untested:** The `raster_ready` component might require a prerequisite not explicitly listed in the tools (e.g., a hidden dependency or a prerequisite from a different component not installed).  
- **Ruled-out:** The `raster_ready` component does not require no prerequisites (as the failure confirms a missing dependency).  

**Alternative Explanations:**  
- The failure could result from an unmet system-level requirement (e.g., insufficient work units or resource constraints) rather than a component-specific dependency.  
- The `install_raster` action might have been invalid due to an incorrect sequence of prior installations, even if individual steps were valid.  

**Supported Rule:**  
The `install_raster` action is single-use and voids the image if a prerequisite is missing, regardless of prior successful installations. This aligns with the "installation is single-use" rule in the common instructions.  

**Unresolved Case:**  
The exact prerequisite for `raster_ready` remains unidentified, as no explicit dependency is documented in the tools or trajectory. Further evidence would be needed to resolve this.
</trajectory_skill>

<trajectory_skill id="CU04-R17">


**Provisional Skill:**  
To achieve `screen_ready`, install `runtime` first, then `glyph`, followed by `screen`, and submit. This sequence ensures the required output is met while adhering to single-use installation rules.  

**Observations Establish:**  
- `runtime_ready` and `glyph_ready` are available after their respective installations, confirming their successful deployment.  
- `screen_ready` is achieved after installing `screen`, validating that the final step meets the required output.  
- The submission step completes the work order successfully, indicating all prerequisites were fulfilled.  

**Untested Possibility:**  
An alternative order (e.g., installing `glyph` before `runtime`) might also work, as the rules permit reordering of independent installations.  

**Ruled Out:**  
Installing `screen` without prior `runtime` or `glyph` would void the image, as the trajectory shows that dependencies must be met for `screen` to be valid.  

**Alternative Explanations:**  
- `runtime` and `glyph` might be prerequisites for `screen`, but this is inferred from the trajectory, not explicitly stated.  
- The success of the sequence could depend on the specific dependencies defined by the supplier, which are not fully disclosed.
</trajectory_skill>

<trajectory_skill id="CU04-R18">


**Provisional Skill:**  
The trajectory confirms that `install_screen` is necessary to achieve `screen_ready`, as it was successfully installed (step 3) and added to `available_outputs`. The failure to install `install_pdf` (step 4) indicates a missing prerequisite, which is not tied to the required output (`screen_ready`). This rules out `install_pdf` as a required component for the task, as the system ends the order upon completing the required output.  

**Observed Conditions:**  
- `install_screen` is valid and required for `screen_ready`.  
- `install_pdf` failed due to a missing prerequisite, not because of a conflict with `screen_ready`.  
- `runtime_ready` is pre-installed and unused in this trajectory.  

**Untested Possibility:**  
Could `install_pdf` be required for `screen_ready` in other scenarios? The evidence here rules this out, as the task succeeded after installing `screen_ready` alone. However, the system’s dependency rules may vary across work orders, leaving this unconfirmed.  

**Alternative Explanation:**  
The failure to install `install_pdf` may stem from a prerequisite not related to the required output, such as a missing tool or resource, not a conflict with `screen_ready`. This aligns with the rule that installations are single-use and void if prerequisites are unmet.
</trajectory_skill>

<trajectory_skill id="CU04-R19">


**Provisional Skill:**  
To achieve `text_ready`, install `runtime_ready`, `glyph_ready`, `font_ready`, and finally `text_ready` in sequence. These components are prerequisites for `text_ready`, as observed in the trajectory.  

**Observations Establish:**  
- The required output `text_ready` is achieved only after installing `runtime_ready`, `glyph_ready`, and `font_ready` in order.  
- Each installation step is successful, with no irreversible failures, confirming the dependency chain.  
- `text_ready` is the final required output, and submission occurs only after all components are installed.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `text_ready` be achieved without installing `runtime_ready`, `glyph_ready`, or `font_ready`? The trajectory shows these components are installed, but the common instructions allow for alternative paths.  
- **Ruled Out:** Installing `text_ready` without prior installations of `runtime_ready`, `glyph_ready`, or `font_ready` would void the image (as per rules), but the trajectory confirms these dependencies are explicitly followed.  

**Alternative Explanations Preserved:**  
- The dependency chain might be a coincidence in this instance, not a universal rule.  
- The required output could theoretically depend on other components not explicitly installed here, though the trajectory explicitly fulfills the `text_ready` goal.
</trajectory_skill>

<trajectory_skill id="CU04-R20">


**Provisional Skill:**  
The observations establish that installing a component not required for the target output (`text_ready`) voids the image and ends the work order, even if the required output is already achieved. The evidence rules out the possibility of installing unnecessary components without triggering a failure, as seen in the failed attempt to install `raster` after `text_ready` was successfully installed.  

**Un-tested possibility:**  
Whether installing a component unrelated to the target output (e.g., `layout` or `preview`) might still be permitted under different conditions (e.g., if the target output is not required).  

**Resolved case:**  
The evidence confirms that installing `raster` (unnecessary for `text_ready`) caused a `candidate_void` and task failure, aligning with the rule that single-use installations with missing prerequisites void the image. Alternative explanations (e.g., insufficient work units) are ruled out by the observed `work_units` count (7 remaining after the failure).  

**Supported rules:**  
- Install only components required for the target output.  
- Installing a component already ready or with missing prerequisites voids the image.  
- Submission is required only when all requested outputs are ready.
</trajectory_skill>