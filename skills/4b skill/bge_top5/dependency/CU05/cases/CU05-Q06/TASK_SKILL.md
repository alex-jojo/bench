<trajectory_skill id="CU05-R01">


**Provisional Skill:**  
The trajectory establishes that installing components in the order of `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, and finally `export` ensures the successful delivery of `export_ready`. This sequence is validated by the observations, where each installation step progresses toward the required output without failure.  

**Observed Conditions:**  
- The `export_ready` output is only achieved after all preceding components (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`) are installed.  
- The installation of each component reduces work units and expands `available_outputs`, confirming the dependency chain.  
- The final `submit_installation` action succeeds when all required outputs are ready, aligning with the rule to submit only when requested outputs are fulfilled.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Installing `export` before the prerequisite components (e.g., `runtime`, `glyph`, etc.) would violate the dependency rules, as the trajectory shows `export` is installed last.  
- **Untested:** Alternative sequences for prerequisite components (e.g., installing `layout` before `pdf`) might also work, but the trajectory only confirms one valid path.  

**Alternative Explanations:**  
- The dependency chain could be satisfied by any valid order of prerequisite components, as long as they are installed before `export`.  
- The success of the submission depends on the presence of all required outputs, not the order of installations beyond dependencies.  

This skill reflects the observed dependency hierarchy but preserves the possibility of alternative valid sequences for prerequisite components.
</trajectory_skill>

<trajectory_skill id="CU05-R09">


**Provisional Skill:**  
The trajectory establishes that installing components in the sequence `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, and finally `install_pdf` successfully achieves the required output `pdf_ready`. This sequence ensures all prerequisites are met, as each subsequent installation builds on the prior state.  

**Observed Conditions:**  
- The `pdf_ready` output is confirmed via the final `submit_installation` step.  
- All components are installed in order, with no irreversible failures reported.  
- The system allows reordering of independent installations (as per common instructions), but the trajectory demonstrates one valid path.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** A different installation order (e.g., skipping `install_runtime` first) might still work if dependencies are not strictly enforced.  
- **Ruled-Out:** Installing a component already in `available_outputs` (e.g., `runtime_ready` before `install_runtime`) would void the image, as per the "single-use" rule.  

**Alternative Explanations:**  
- The success of `pdf_ready` could depend on the cumulative state of installed components, not individual steps.  
- The order might not be critical if all components are installed in parallel, though the trajectory shows sequential installation.  

**Key Rule:**  
The required output `pdf_ready` is achieved by installing all necessary components in any legal order, as long as dependencies are met. The trajectory provides one valid example, but other sequences may also work.
</trajectory_skill>

<trajectory_skill id="CU05-R11">


**Provisional Skill:**  
The required output `preview_ready` is achieved by installing the `Preview` component after ensuring all other components (e.g., `runtime`, `glyph`, `font`, etc.) are installed, as observed in the trajectory. The submission is valid once `preview_ready` is confirmed, even if intermediate steps involve installing non-essential components.  

**Observations Establish:**  
- Installing `Preview` (step 7) directly produces `preview_ready`, which is the target output.  
- All prior installations (e.g., `runtime`, `glyph`, `font`) are successful and do not void the image, indicating no prerequisites for `preview_ready` beyond its own installation.  
- The submission (step 8) is valid when `preview_ready` is present, regardless of other outputs.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Could `Preview` be installed without prior components (e.g., `runtime`, `glyph`) and still achieve `preview_ready`? The trajectory does not test this, as the required output was achieved via the observed sequence.  
- **Ruled Out:** Installing `Preview` while another component (e.g., `runtime`) is already ready would void the image, but this did not occur in the trajectory.  

**Alternative Explanations:**  
- The trajectory’s success may rely on the order of installations, but the common instructions allow reordering of independent installations.  
- The presence of other outputs (e.g., `runtime_ready`, `font_ready`) may be coincidental or part of a broader system requirement not explicitly tied to `preview_ready`.  

**Key Rule:**  
Install `Preview` when it is not already ready; submission is valid once `preview_ready` is confirmed. Other components may be installed but are not strictly required for the target output.
</trajectory_skill>

<trajectory_skill id="CU05-R13">


**Provisional Skill:**  
The trajectory demonstrates that the required output `print_ready` is achieved by installing the `print` component after sequentially installing other components (runtime, glyph, font, text, raster). This sequence ensures all prerequisite components are available, though dependencies between components are not explicitly defined in the rules.  

**Observations Establish:**  
- The `print` component is the final required output, and its installation (step 6) completes the task.  
- Each installation step (runtime, glyph, font, text, raster) is successful and adds its respective `ready` output to the available_outputs list.  
- The required_output (`print_ready`) is achieved only after installing `print`, implying a dependency on prior installations, even though the rules do not explicitly state such dependencies.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether installing `print` without prior components (e.g., skipping runtime or glyph) could still yield `print_ready`. The trajectory assumes prior installations are necessary, but this is not confirmed by the evidence.  
- **Ruled-Out:** Installing `print` without the other components would void the image (per rules), as the trajectory shows the required output is only achieved after all prior installations.  

**Alternative Explanations:**  
- The sequence of installations may be a test case design choice, not a mandatory dependency.  
- The required_output could theoretically be achieved via a different path, but the trajectory’s steps are the only observed valid path.
</trajectory_skill>

<trajectory_skill id="CU05-R14">


**Provisional Skill:**  
The required output `print_ready` was not installed, leading to task failure. The failure of `install_export` (status: `candidate_void`) indicates a missing prerequisite for that step, but the critical issue remains unmet delivery of `print_ready`.  

**Observations:**  
- `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, and `runtime_ready` were successfully installed.  
- `install_export` failed due to a missing prerequisite, but this is unrelated to the required output `print_ready`.  
- The task failed because `print_ready` was never installed, despite the presence of other components.  

**Untested Possibility:**  
`install_export` might be a prerequisite for `print_ready`, but this is unconfirmed. The failure of `install_export` does not directly explain the task’s failure, as `print_ready` was never attempted.  

**Ruled Out Explanation:**  
The task failure is not due to `install_export`’s failure but due to the absence of `print_ready`, which is the explicitly required output. The system’s rules require `print_ready` to be installed for task completion, and it was never installed in this trajectory.  

**Alternative Explanations:**  
- The `install_export` failure could be a side effect of missing dependencies unrelated to `print_ready`.  
- The required output `print_ready` might depend on uninstalled components (e.g., `layout_ready` or `pdf_ready`), but this is not observed in the trajectory.  

**Key Rule:**  
The task requires `print_ready` to be installed. If it is not installed, the task fails, regardless of other components.
</trajectory_skill>