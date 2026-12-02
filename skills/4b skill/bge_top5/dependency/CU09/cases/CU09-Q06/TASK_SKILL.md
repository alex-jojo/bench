<trajectory_skill id="CU09-R01">


**Provisional Skill:**  
To achieve the required output `export_ready`, the installation sequence must include `install_runtime`, `install_glyph`, `install_font`, `install_layout`, `install_pdf`, and finally `install_export`. This order ensures all prerequisite components are installed before the final export component, as evidenced by the trajectory where each step added a new output to `available_outputs` until `export_ready` was achieved.  

**Observed Conditions:**  
- The trajectory confirms that installing components in this specific order (runtime → glyph → font → layout → pdf → export) leads to the successful delivery of `export_ready`.  
- Each installation step reduced `work_units` and incremented `remaining_calls`, aligning with the rule that installation consumes work units and progresses the task.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could `install_export` be installed independently of the other components?  
- **Evidence Rules Out:** The trajectory shows that installing `export_ready` only after all other components are installed is necessary for success. Without prior installations, `export_ready` would not be achievable (as per the single-use installation rule).  

**Alternative Explanations:**  
- The sequence may be coincidental to the trajectory’s specific starting conditions (e.g., `runtime_ready` was already available initially).  
- Other component orders might also work, but the evidence does not confirm this.  

**Applicability:**  
This skill applies to work orders requiring `export_ready` as the final output, assuming the same dependency structure.
</trajectory_skill>

<trajectory_skill id="CU09-R02">


**Provisional Skill:**  
The installation of `export_ready` failed due to a missing prerequisite, as evidenced by the `candidate_void` outcome during the `install_export` attempt. The observations confirm that `glyph_ready`, `font_ready`, and `runtime_ready` were available after step 3, but `export_ready` could not be installed.  

**Established Conditions:**  
- `install_export` requires a prerequisite not present in the available outputs (`glyph_ready`, `font_ready`, `runtime_ready`).  
- The failure is not due to insufficient work units (units remained at 8) or invalid tool use.  
- The `required_output` (`export_ready`) was not achieved, violating the work order’s goal.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Ruled Out:** `install_export` could be installed independently without prerequisites (failed due to missing dependencies, not tool misuse).  
- **Untested:** The prerequisite for `export_ready` may involve a component not tracked in `available_outputs` (e.g., `layout_ready` or `pdf_ready`), though none were installed in the trajectory.  

**Alternative Explanations Preserved:**  
- The failure might stem from a hidden dependency not explicitly listed in the tools or starting stock.  
- The `candidate_void` could result from a system-level constraint, not just missing components.  

**Rules Applied:**  
- Installation is single-use; reinstalling a component voids the image.  
- `submit_installation` is only valid when all required outputs are ready.  
- Missing prerequisites invalidate the installation attempt.
</trajectory_skill>

<trajectory_skill id="CU09-R06">


**Provisional Skill:**  
The installation of the `glyph_ready` component is confirmed as successful, as evidenced by the trajectory where `install_glyph` was executed and the output `glyph_ready` was added to `available_outputs` (Step 1). The task’s required output (`glyph_ready`) was achieved, and no prerequisites for this installation were missing.  

**Observed Conditions:**  
- The initial state included `runtime_ready` but no other components.  
- `install_glyph` (Step 1) successfully produced `glyph_ready`, with work units reduced by 1 (from 11 to 10).  
- Subsequent installations (`install_font`, `install_layout`, `install_text`) were completed without failure, but `install_print` (Step 5) failed due to a missing prerequisite, voiding the candidate and ending the work order.  

**Untested Possibility vs. Evidence-Ruled-Out Case:**  
- **Untested possibility:** The failure of `install_print` (Step 5) could be due to a missing prerequisite unrelated to the required output (`glyph_ready`). The trajectory does not specify which prerequisite was missing, leaving this unconfirmed.  
- **Evidence-rules-out case:** The required output (`glyph_ready`) was definitively achieved, so the task’s failure cannot be attributed to the absence of `glyph_ready`. The failure is instead tied to the `install_print` step, which is unrelated to the core requirement.  

**Alternative Explanations:**  
- The `install_print` failure may stem from a dependency on a component not listed in `available_outputs` (e.g., a missing `print_ready` prerequisite).  
- The task’s failure could be a system error unrelated to the required output, though the trajectory explicitly states the failure reason as "missing processing prerequisite."  

**Key Rule Preservation:**  
- **Single-use installation:** Installing a component already ready (e.g., `runtime_ready`) or with missing prerequisites voids the image. However, `glyph_ready` was successfully installed without violating this rule.  
- **Required output focus:** The task’s success hinges solely on `glyph_ready`, which was achieved, despite subsequent failures in unrelated steps.  

**Conclusion:**  
The trajectory confirms that `glyph_ready` was successfully installed, satisfying the task’s requirement. The failure of `install_print` is an isolated event, not affecting the core objective. Future tasks should prioritize verifying prerequisites for critical components while accounting for potential systemic errors in non-essential steps.
</trajectory_skill>

<trajectory_skill id="CU09-R11">


**Provisional Skill:**  
The installation of the `preview_ready` output is valid when the required output is `preview_ready`, and it can be executed directly after installing prerequisite components (e.g., `runtime_ready`, `font_ready`, etc.) without violating the single-use installation rule.  

**Observations Established:**  
- The trajectory confirms that installing `install_preview` (Preview component) successfully produces `preview_ready` when executed after other components (e.g., `runtime`, `font`, `text`, `screen`).  
- The work order ends successfully with `preview_ready` achieved via direct installation, not requiring additional dependencies explicitly stated in the trajectory.  

**Tested vs. Untested Possibilities:**  
- **Tested:** Installing `preview_ready` directly is valid when no prior dependencies are explicitly required (e.g., the trajectory shows success without prior `preview`-related installations).  
- **Untested:** Whether `preview_ready` depends on other components (e.g., `layout_ready`, `glyph_ready`) not mentioned in the trajectory remains unconfirmed. The evidence does not rule out the possibility that such dependencies exist but were not triggered in this case.  

**Alternative Explanations Preserved:**  
- The success of `install_preview` could be due to the absence of prior `preview`-related installations (e.g., `preview_ready` was not already present).  
- The single-use rule was not violated because `preview_ready` was not already ready at the start of the trajectory.  

**Rule Applicability:**  
- The `submit_installation` tool is valid when all required outputs (e.g., `preview_ready`) are achieved via legal installations.  
- The trajectory confirms that installing components in sequence (e.g., `runtime`, `font`, `text`, `screen`, then `preview`) is a valid strategy for achieving the target output.  

**Unresolved Cases:**  
- Whether `preview_ready` requires specific prior installations (e.g., `layout_ready`, `glyph_ready`) is not confirmed by this trajectory.  
- The role of `work_units` and `remaining_calls` in determining installation order or success is not explicitly tied to the outcome here.
</trajectory_skill>

<trajectory_skill id="CU09-R13">


**Provisional Skill:**  
Install components in sequence to achieve `print_ready`, then submit.  

**Observations:**  
- The trajectory installs `runtime`, `glyph`, `font`, `layout`, `pdf`, `raster`, and finally `print` in order, culminating in `print_ready`.  
- Each installation step is successful, with no irreversible failures.  
- `submit_installation` is called once all required outputs (`print_ready`) are ready, confirming completion.  

**Tested vs. Untested Possibilities:**  
- **Tested:** Installing `print` after all prerequisite components (e.g., `runtime`, `font`, `layout`) is validated by the trajectory.  
- **Untested:** Alternative sequences (e.g., installing `print` before `pdf` or `raster`) are not explored. The evidence does not rule out other valid orders, as the problem states a single example cannot establish universal rules.  

**Alternative Explanations:**  
- The required output (`print_ready`) may depend on a subset of components, but the trajectory includes all installed components as part of the process.  
- The order of installations could vary if dependencies were explicitly defined, but the rules do not enforce such constraints.  

**Rules Applicable:**  
- Install only missing components needed for `required_output` (`print_ready`).  
- Reuse supplied outputs; install in sequence to avoid voiding the image.  
- Submit when all requested outputs are ready.  

**Unresolved Cases:**  
- Whether non-sequenced installations (e.g., `print` before `pdf`) could still satisfy `print_ready` without voiding the image.  
- Whether `runtime` or other components are strictly necessary for `print_ready` beyond the trajectory’s demonstrated steps.
</trajectory_skill>