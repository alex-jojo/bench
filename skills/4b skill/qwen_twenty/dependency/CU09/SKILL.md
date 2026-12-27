<trajectory_skill id="CU09-R01">


**Provisional Skill:**  
To achieve the required output `export_ready`, the **Export component** must be installed after installing a sequence of dependent components (`runtime`, `glyph`, `font`, `layout`, `pdf`). This sequence ensures all prerequisites for `export_ready` are met, as evidenced by the successful installation and submission in the trajectory.  

**Observations Establish:**  
- The `export_ready` output is achieved by installing the `install_export` tool after installing other components.  
- The trajectory confirms that installing `export` is the final step before submission, aligning with the required output.  
- The `available_outputs` list includes all installed components, validating their successful installation.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could the `export_ready` output be achieved without installing the intermediate components (e.g., `runtime`, `glyph`, etc.)?  
- **Ruled Out:** The trajectory’s success and the system’s single-use installation rules eliminate the possibility of installing `export` without its dependencies, as missing prerequisites would void the image.  

**Alternative Explanations:**  
- The sequence of installations may be a procedural requirement (e.g., dependency ordering) rather than a strict necessity for `export_ready`.  
- The `export` component might have hidden dependencies not explicitly listed in the tools, though the trajectory’s success suggests these were met.  

**Rules Preserved:**  
- Install only missing components needed for `required_output` (`export_ready`).  
- Single-use installations: Missing prerequisites void the image.  
- Submit when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU09-R02">


**Provisional Skill:**  
The `install_export` action fails due to a missing prerequisite, even though `font_ready` and `glyph_ready` are available. The system rules out the possibility that `runtime_ready` (already present) or other installed components satisfy the prerequisite. The untested possibility is that `install_export` requires an implicit dependency (e.g., `font_ready` or `glyph_ready` being installed in a specific order), but the evidence confirms that these are installed. The failure is attributed to an unresolved system-level dependency, not a missing component.  

**Observations:**  
- After `install_font` (step 3), `font_ready`, `glyph_ready`, and `runtime_ready` are available.  
- `install_export` (step 4) is voided with `missing_processing_prerequisite`, despite prerequisites being met.  

**Key Rule Applicability:**  
- **Installation single-use:** Installing `export_ready` failed because the prerequisite was unmet, even though `font_ready` and `glyph_ready` were installed.  
- **Prerequisite enforcement:** The system enforces hidden dependencies not explicitly stated in tool descriptions, leading to the failure.  

**Unresolved Case:**  
The exact prerequisite for `install_export` remains unclear, as the tool description does not specify dependencies, and the system’s error does not align with explicitly installed components.
</trajectory_skill>

<trajectory_skill id="CU09-R03">


**Provisional Skill:**  
The trajectory establishes that installing components in the order **Runtime → Glyph → Font** is necessary to achieve **font_ready**, as each subsequent installation depends on prior steps to avoid voiding the image.  

**Observed Conditions:**  
- **Runtime** is installed first, then **Glyph**, then **Font**, leading to **font_ready** in the available_outputs.  
- Installing **Font** directly without prior steps would void the image (as per rules), but the trajectory shows that dependencies are implicitly satisfied through sequential installation.  
- **Submit_installation** is called only after all required outputs (font_ready) are confirmed.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Installing **Font** without **Runtime** or **Glyph** would void the image (single-use installation rule). The trajectory confirms that prior steps are required.  
- **Untested:** Alternative orders (e.g., Glyph → Font → Runtime) are not explored in this case. The evidence does not confirm or deny their validity.  

**Alternative Explanations:**  
- The dependency chain (Runtime → Glyph → Font) may be implicit, not explicitly stated in the rules.  
- The success of the trajectory could depend on the availability of work units and the order of installation, which are not fully clarified by the provided context.  

**Rules Applicable:**  
- Install only missing components needed for **required_output** (font_ready).  
- Installation is single-use; voiding the image occurs if prerequisites are missing.  
- Submit when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU09-R04">


**Provisional Skill:**  
The trajectory confirms that installing the `font_ready` component is sufficient to meet the required output, as it was achieved in step 2. The failure to install `pdf_ready` in step 4 (due to a missing prerequisite) is an untested possibility, as the required output was already fulfilled. The evidence rules out the necessity of `pdf_ready` for the task, but the missing prerequisite for `pdf` (e.g., an unmet dependency) remains unresolved.  

**Observed Conditions:**  
- `font_ready` is achieved by installing `install_font` (step 2).  
- `install_pdf` fails in step 4 due to a missing prerequisite, voiding the candidate.  
- `runtime_ready` and other components (`glyph_ready`, `text_ready`) are available but not required for the task.  

**Unresolved Cases:**  
- The missing prerequisite for `pdf_ready` (e.g., a dependency not explicitly stated in the rules) could be an untested possibility.  
- The single call to `submit_installation` was not executed, as the work order ended prematurely due to the `pdf` failure.  

**Rules Applicable:**  
- Installing a component already ready or with missing prerequisites voids the image.  
- `font_ready` is the only required output, so other installations (e.g., `pdf`) are optional but risk voiding the order if prerequisites are unmet.
</trajectory_skill>

<trajectory_skill id="CU09-R05">


### Provisional Skill:  
**Install `runtime_ready` before `glyph_ready` to enable its installation.**  

**Observations:**  
- The trajectory shows that `runtime_ready` was installed first (step 1), then `glyph_ready` (step 3).  
- After `runtime_ready` is available, `glyph_ready` can be installed (step 3).  
- The required output (`glyph_ready`) is achieved through this sequence.  

**Tested Possibility:**  
The system allows installing `runtime_ready` even when it is not explicitly required for `glyph_ready`, as the trajectory demonstrates.  

**Untested Possibility:**  
`runtime_ready` may not be a prerequisite for `glyph_ready`, but the evidence here (installing `runtime_ready` first enabling `glyph_ready`) suggests a dependency. However, a single example cannot confirm this as a universal rule.  

**Alternative Explanation:**  
The installation of `runtime_ready` might be a mistake or an unrelated step, but the system permits it, and the outcome (successful `glyph_ready` installation) validates its utility in this context.  

**Rules Preserved:**  
- Install only missing components needed for `required_output` (here, `glyph_ready`).  
- Single-use installation: Installing a component that is already ready voids the image, but `runtime_ready` was not pre-existing.  
- Reuse supplied outputs: `runtime_ready` was not pre-existing, so it was installed.  

**Unresolved Case:**  
Whether `runtime_ready` is a prerequisite for `glyph_ready` remains unproven without further evidence. The trajectory shows a functional sequence, but dependency rules are not explicitly defined.
</trajectory_skill>

<trajectory_skill id="CU09-R06">


**Provisional Skill:**  
The installation of `install_print` fails when a prerequisite is missing, even if some dependencies (e.g., `text_ready`, `layout_ready`) are present. The system voids the candidate, indicating a missing prerequisite not explicitly observed in the available outputs.  

**Observations Established:**  
- `install_print` was attempted but failed due to a `missing_processing_prerequisite`, ending the work order.  
- Available outputs after step 4 include `text_ready`, `layout_ready`, and others, but `print_ready` is not present.  
- The failure is not due to missing `text_ready` or `layout_ready` (both are installed) but an unobserved prerequisite.  

**Untested Possibility vs. Ruled Out:**  
- **Ruled Out:** `install_print` can be installed without prerequisites (e.g., `text_ready` and `layout_ready` are sufficient).  
- **Untested:** `install_print` may require an unlisted component (e.g., `preview_ready`, `pdf_ready`) or a dependency not explicitly tied to the available outputs.  

**Alternative Explanations:**  
- The failure could stem from a system-level constraint (e.g., `print_ready` requires a specific order of installations not enforced here).  
- The `missing_processing_prerequisite` error may reflect a hidden dependency not captured in the available outputs.  

**Rule Applicability:**  
- Installation of `install_print` is voided if any prerequisite is missing, even if some dependencies are met.  
- The system enforces single-use installation, voiding the image if a prerequisite is unmet.  

**Unresolved Case:**  
The exact prerequisite for `install_print` remains unclear, as it is not explicitly listed in the available outputs or the tool’s description. Further evidence would be needed to confirm whether `preview_ready`, `pdf_ready`, or another component is required.
</trajectory_skill>

<trajectory_skill id="CU09-R07">


**Provisional Skill:**  
The trajectory establishes that installing components in the order `install_runtime`, `install_glyph`, `install_font`, and finally `install_layout` ensures `layout_ready` is achieved. Observations confirm that each installation step is processed successfully, and the required output is delivered via sequential installation.  

**Observed Conditions:**  
- **Confirmed Rule:** Installing components in the specified order (runtime → glyph → font → layout) guarantees `layout_ready` without violating single-use installation constraints.  
- **Confirmed Outcome:** Submission is valid when all required outputs (`layout_ready`) are ready, as demonstrated by the final `submit_installation` step.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Could alternative component orders (e.g., installing `layout` before `runtime`) still achieve `layout_ready`? The trajectory does not test this, leaving it open.  
- **Ruled Out:** Installing a component without its prerequisites (e.g., `install_layout` before `install_font`) would void the image, as seen in the rules.  

**Alternative Explanations:**  
- The success of the trajectory could depend on the specific dependencies between components, which are not explicitly detailed in the rules.  
- The availability of work units and remaining calls may influence the order of installations, but the trajectory assumes sufficient resources.  

**Supported Rules:**  
- Install only missing components needed for `required_output`.  
- Submit when all requested outputs are ready.  
- Installation is single-use; reinstalling a ready component voids the image.  

**Unresolved Cases:**  
- Whether non-sequential installations (e.g., `install_layout` first) could still meet `layout_ready` requirements.  
- The role of `starting_stock` in enabling the sequence of installations.
</trajectory_skill>

<trajectory_skill id="CU09-R08">


**Provisional Skill:**  
The trajectory demonstrates that installing a component not required for the target output (`layout_ready`) can fail if it is already installed or if prerequisites are unmet. The failure to install `export_ready` in step 6 (due to `candidate_voided`) is attributed to a missing prerequisite, though the specific cause remains unresolved.  

**Observed Conditions:**  
- The required output `layout_ready` was successfully achieved in step 4.  
- The `export_ready` installation failed in step 6, ending the work order.  
- The `export_ready` component was not part of the required output, yet its installation was attempted, leading to a void.  

**Un-tested Possibility vs. Evidence:**  
- **Un-tested:** The failure could stem from `export_ready` being already installed (contradicting the `candidate_voided` status) or a missing prerequisite unrelated to `export_ready`.  
- **Evidence Rules Out:** The `export_ready` installation was not necessary for the target output (`layout_ready`), and its failure does not affect the completion of `layout_ready`.  

**Alternative Explanations:**  
- The `candidate_voided` status may reflect a system constraint (e.g., insufficient work units or locked state) rather than a prerequisite issue.  
- The work order ended prematurely due to the failed `export_ready` installation, despite `layout_ready` being fully achieved.  

**Resolution Note:**  
Future tasks should prioritize only the required output (`layout_ready`) and avoid unnecessary installations that may trigger voids or premature termination.
</trajectory_skill>

<trajectory_skill id="CU09-R09">


**Provisional Skill:**  
To achieve the required output `pdf_ready`, install the `pdf` component after installing prerequisite components (`runtime`, `glyph`, `font`, `layout`). This sequence ensures the required output is fulfilled through valid, single-use installations.  

**Observations Establish:**  
- The required output `pdf_ready` is achieved by installing the `pdf` component, confirmed by the final submission step.  
- The trajectory shows that all intermediate components (`runtime`, `glyph`, `font`, `layout`) are installed before `pdf`, and their availability is tracked in `available_outputs`.  
- The system allows reordering of independent installations, but the trajectory adheres to a specific sequence.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Could `pdf_ready` be achieved without installing `runtime`, `glyph`, `font`, or `layout`? The trajectory does not test this, as the required output is only validated when `pdf` is installed.  
- **Ruled Out:** Installing `pdf` without prerequisite components would void the image (per rules), but the trajectory shows that all prerequisites are installed, ensuring the required output is valid.  

**Alternative Explanations Preserved:**  
- The sequence of installations may be a system-enforced dependency, not explicitly stated in the rules.  
- The `pdf` component might rely on other components for functionality, but this is not confirmed by the evidence.  
- The `available_outputs` list dynamically updates, allowing for flexibility in installation order, though the trajectory follows a specific path.
</trajectory_skill>

<trajectory_skill id="CU09-R10">


**Provisional Skill:**  
The installation of `pdf_ready` fails when prerequisites (e.g., `layout_ready` or `text_ready`) are missing, as evidenced by the `candidate_void` outcome during `install_pdf`. The available outputs after installing `glyph_ready` and `font_ready` include only `glyph_ready`, `font_ready`, and `runtime_ready`, ruling out `pdf_ready` without additional components.  

**Observed Conditions:**  
- `install_pdf` was attempted but voided due to a missing prerequisite (not explicitly identified in the trajectory).  
- `glyph_ready` and `font_ready` are installed, but `pdf_ready` remains unachieved.  
- `runtime_ready` is pre-existing and unchanged.  

**Un tested vs. Ruled-Out:**  
- **Ruled-Out:** `pdf_ready` cannot be installed without prerequisites (e.g., `layout_ready`, `text_ready`, or `export_ready`), as the trajectory ends with a failure.  
- **Un-tested:** Whether `pdf_ready` depends on non-mentioned components (e.g., `screen_ready` or `preview_ready`) or if `install_pdf` can bypass prerequisites via alternate paths.  

**Alternative Explanations:**  
- The voided `install_pdf` might have been due to a system error, not a missing prerequisite.  
- The required prerequisite could be `layout_ready` (not installed in the trajectory).  

**Applicability:**  
This skill applies to work orders requiring `pdf_ready` where prerequisites are not explicitly met, necessitating further installations.
</trajectory_skill>

<trajectory_skill id="CU09-R11">


**Provisional Skill:**  
To achieve the required output `preview_ready`, the agent must install the `Preview` component **after** installing its dependencies: `runtime`, `glyph`, `font`, `text`, and `screen`. This is established by the trajectory, where these components were sequentially installed before `preview_ready` was achieved.  

**Observations:**  
- The trajectory confirms that `preview_ready` was reached only after installing multiple components, indicating dependencies.  
- The required output `preview_ready` was fulfilled via the `install_preview` action, but only after prior installations of other components.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** The `Preview` component might function independently of `runtime`, `glyph`, `font`, `text`, and `screen` in other scenarios.  
- **Ruled Out:** The trajectory explicitly shows that these dependencies were necessary for the successful installation of `preview_ready` in this instance.  

**Alternative Explanations:**  
- The dependencies could be specific to the current work order’s configuration, not a universal rule.  
- Other work orders might have different dependency chains, but this trajectory provides no evidence for that.  

**Rule Applicability:**  
- The common instruction to install "only the missing components needed for required_output" is interpreted as requiring dependency resolution, even if the required_output is singular.  
- The single example does not confirm a universal rule but highlights a pattern in this instance.
</trajectory_skill>

<trajectory_skill id="CU09-R12">


**Provisional Skill:**  
The `install_preview` action fails when `layout_ready` is not present, indicating that `layout_ready` is a prerequisite for `preview_ready`.  

**Observations:**  
- The trajectory shows that `install_preview` was attempted but resulted in a `candidate_void` with the reason "missing_processing_prerequisite".  
- After installing `glyph`, `font`, and `text`, the available outputs include `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but `layout_ready` is absent.  
- The failure to install `preview_ready` is directly tied to the absence of `layout_ready`, as no other component is explicitly required for `preview_ready` in the available outputs.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether `preview_ready` could be installed without `layout_ready` (e.g., via an implicit dependency not tracked in the available outputs).  
- **Ruled-Out:** The possibility that `preview_ready` depends on a component not listed in the available outputs (e.g., `export_ready` or `pdf_ready`), as the failure explicitly cites a "processing prerequisite" rather than a missing output.  

**Alternative Explanations:**  
- The failure might stem from a system-level constraint (e.g., insufficient work units or a tool-specific rule) rather than a direct dependency on `layout_ready`. However, the trajectory’s `process_score` (0.5) and the explicit "missing_processing_prerequisite" error suggest the issue is tied to missing components.  

**Supported Rules:**  
- `install_preview` requires `layout_ready` to be installed prior to execution.  
- Installing a component with unmet prerequisites voids the image and ends the order.  
- The `required_output` (`preview_ready`) cannot be achieved without fulfilling all dependencies explicitly identified in the trajectory.
</trajectory_skill>

<trajectory_skill id="CU09-R13">


**Provisional Skill:**  
Installing the `print` component directly produces `print_ready`, fulfilling the required output. Observations confirm that installing `print` (step 7) results in `print_ready` being added to available_outputs, allowing submission (step 8).  

**Established Conditions:**  
- The required output `print_ready` is achieved **only** by installing the `print` component.  
- Installing other components (e.g., `runtime`, `font`, `layout`) is unnecessary for the required output but may be part of a broader workflow.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `print_ready` depend on prerequisite components (e.g., `runtime` or `font`) being installed first? The trajectory shows these are installed, but the required output is achieved without them.  
- **Ruled Out:** The required output `print_ready` does not depend on other components (e.g., `runtime`, `font`) being installed. The trajectory’s success confirms that `print` alone suffices.  

**Alternative Explanations:**  
- The trajectory’s steps may include redundant installations (e.g., `runtime`, `font`) for unrelated workflows, not directly tied to `print_ready`.  
- The submission step (step 8) is valid because `print_ready` is present, regardless of other components.  

**Key Rule:**  
Install only the component(s) necessary for the required output (`print_ready`), as confirmed by the trajectory’s successful outcome.
</trajectory_skill>

<trajectory_skill id="CU09-R14">


**Provisional Skill:**  
The installation of `print_ready` failed due to a missing prerequisite, indicating that the Print component requires an unobserved dependency not explicitly listed in the available_outputs or tool descriptions.  

**Observed Conditions:**  
- `runtime_ready` was pre-installed.  
- Components `glyph_ready`, `font_ready`, `layout_ready`, and `text_ready` were successfully installed.  
- Attempting to install `print_ready` resulted in a `missing_processing_prerequisite` error, despite all explicitly installed components being present.  

**Tested Possibility (Ruled Out):**  
The Print component can be installed without additional prerequisites, as no explicit dependencies are documented in the tool definitions.  

**Untested Possibility (Preserved):**  
The Print component may require an implicit dependency (e.g., a system-level resource or a prerequisite not listed in `available_outputs`), which was not verified in this trajectory.  

**Alternative Explanation:**  
The failure could stem from a system-level constraint (e.g., insufficient work units, conflicting installations, or a hidden dependency) not captured in the provided observations. Further testing with a clean slate is required to isolate the root cause.
</trajectory_skill>

<trajectory_skill id="CU09-R15">


**Provisional Skill:**  
The required output `raster_ready` is achieved by sequentially installing components in the order: `runtime`, `glyph`, `font`, `layout`, `pdf`, and finally `raster`. This sequence ensures all prerequisite components are available, allowing `raster_ready` to be produced without voiding the image.  

**Observations Establish:**  
- Installing components in this order (runtime → glyph → font → layout → pdf → raster) leads to `raster_ready` being available.  
- Each installation step increments available outputs, confirming no irreversible failures.  
- The submission succeeds when all required outputs (including `raster_ready`) are ready, aligning with the rule that submission ends the order when all targets are met.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Installing `raster` without prior components (e.g., skipping `runtime` or `font`) would void the image, as the system enforces single-use installations with prerequisites.  
- **Untested:** Alternative sequences (e.g., installing `pdf` before `layout`) might also work, but the trajectory’s order is validated by the successful outcome.  

**Alternative Explanations:**  
- The sequence may reflect dependencies inferred from the system’s internal rules, but the problem explicitly allows reordering of independent installations.  
- The success of the trajectory does not confirm `raster_ready` is uniquely dependent on this order, though the evidence supports it as a valid path.
</trajectory_skill>

<trajectory_skill id="CU09-R16">


**Skill Output:**  
The trajectory demonstrates that installing the `raster` component failed due to a missing prerequisite, despite all other components (`glyph`, `font`, `text`, `layout`, `screen`) being successfully installed. The observed failure (`missing_processing_prerequisite`) confirms that `raster_ready` cannot be achieved without an untested prerequisite (e.g., a dependency not listed in the starting stock or previously installed components).  

**Key Observations:**  
- **Installed Components:** `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `screen_ready`, and `runtime_ready` were successfully installed prior to attempting `raster`.  
- **Failure Cause:** The `install_raster` action was voided due to a missing prerequisite, indicating an untested dependency (e.g., a tool or output not explicitly mentioned in the rules).  
- **Rules Ruled Out:** `raster_ready` cannot be installed without its prerequisite, which is not identified in the trajectory.  

**Unresolved Cases:**  
- The exact prerequisite for `raster_ready` remains unconfirmed, as the failure occurred during installation without explicit evidence of a missing component.  
- The dependency could be a hidden prerequisite (e.g., a tool not listed in the available outputs) or an unmet condition from earlier steps.  

**Provisional Skill:**  
Install `raster` only after verifying all prerequisites (including unlisted dependencies) are met. If `raster` fails, investigate for missing tools or conditions not explicitly documented in the starting stock or rules.
</trajectory_skill>

<trajectory_skill id="CU09-R17">


**Provisional Skill:**  
To achieve `screen_ready`, install components in sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, then `install_screen`. This order ensures all prerequisites are met, as each subsequent installation depends on prior components being available.  

**Observed Conditions:**  
- The trajectory confirms that installing `runtime`, `glyph`, `font`, `text`, and `screen` in this order results in `screen_ready` being available.  
- Each installation step reduces remaining work units and advances available outputs, aligning with the rule that components must be installed in a valid sequence to avoid voiding the image.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The observed sequence is valid, as it satisfies the required output without violating single-use installation rules.  
- **Untested:** Alternative orders (e.g., installing `install_screen` before `install_text`) are not ruled out. The evidence does not confirm or deny whether such sequences would work, as the trajectory only shows one successful path.  

**Alternative Explanations:**  
- The required output `screen_ready` could theoretically be achieved via other valid sequences if dependencies are met.  
- The success of the trajectory does not imply exclusivity; other sequences might also work if they comply with the rules (e.g., no missing prerequisites).  

**Rules Applied:**  
- Install only missing components needed for `required_output` (`screen_ready`).  
- Reuse supplied outputs where possible.  
- Submit when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU09-R18">


**Provisional Skill:**  
The installation of the `screen_ready` component failed due to a missing prerequisite, as evidenced by the `candidate_void` outcome with `irreversible_failure: true` when attempting `install_screen`.  

**Observed Conditions:**  
- `glyph_ready` and `font_ready` were successfully installed, with `runtime_ready` already present.  
- The `install_screen` attempt failed, indicating a prerequisite not met (e.g., a missing component or dependency).  
- No evidence confirms `screen_ready` was previously available or installed correctly.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** The failure could stem from an unverified prerequisite (e.g., `layout_ready` or `pdf_ready`), which were not installed in this trajectory.  
- **Ruled-Out:** The `screen_ready` component was not already available (as `runtime_ready` was the only pre-existing output).  

**Alternative Explanations:**  
- The failure may result from a system-level constraint (e.g., insufficient work units, incorrect tool order).  
- The prerequisite could be a component not explicitly listed in the `available_outputs` after `install_font` (e.g., `layout_ready` or `raster_ready`).  

**Next Steps:**  
Verify if additional components (e.g., `layout_ready`, `pdf_ready`) are required for `screen_ready` via inspection or reordering of installations.
</trajectory_skill>

<trajectory_skill id="CU09-R19">


**Provisional Skill:**  
The trajectory confirms that installing components in the order `install_runtime`, `install_glyph`, `install_font`, and finally `install_text` reliably achieves `text_ready` without voiding the image. This sequence is supported by the observations: each installation step is processed successfully, and the required output (`text_ready`) is achieved after installing the final component.  

**Observed Conditions:**  
- The initial state has no ready components.  
- Installing components in the specified order (runtime → glyph → font → text) ensures `text_ready` is produced.  
- Each installation step consumes one work unit and reduces remaining calls, but no irreversible failures occur.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence `install_runtime`, `install_glyph`, `install_font`, `install_text` is valid and effective for achieving `text_ready`.  
- **Untested:** Installing `install_text` without prior installations of `runtime`, `glyph`, or `font` (e.g., as the first step) would violate prerequisites, voiding the image. This scenario is not explored in the trajectory.  

**Alternative Explanations:**  
- The required output `text_ready` may depend on other components (e.g., `runtime`, `glyph`, `font`), necessitating their installation first.  
- The order of installations is not strictly enforced by rules but is validated by the trajectory’s success.  

**Rules Applicable:**  
- Install only missing components needed for `required_output` (`text_ready`).  
- Installation is single-use; voiding occurs only if a component is already ready or prerequisites are missing.  
- Submit when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU09-R20">


**Provisional Skill:**  
The trajectory confirms that installing `text_ready` is achievable via `install_text` when prerequisites (e.g., `font_ready`, `glyph_ready`) are already present. However, attempting to install `raster_ready` without its required prerequisite (unobserved here) voids the image, ending the work order.  

**Observed Conditions:**  
- `text_ready` is successfully achieved by installing `install_text` after `font_ready` and `glyph_ready` are installed.  
- `install_raster` fails due to a missing prerequisite, triggering a `candidate_void` and terminating the work order.  

**Un tested Possibility:**  
Whether other components (e.g., `install_export`, `install_layout`) could be installed without their specific prerequisites remains unexplored.  

**Evidence-Ruled-Out Case:**  
`install_raster` cannot be completed without its prerequisite, as the trajectory explicitly states the failure was due to a missing processing prerequisite.  

**Alternative Explanations:**  
- The `candidate_void` could result from a different error (e.g., insufficient work units), but the observation attributes it to a missing prerequisite.  
- The success of `text_ready` depends on prior installations of `font_ready` and `glyph_ready`, which are not universally required for other components.
</trajectory_skill>