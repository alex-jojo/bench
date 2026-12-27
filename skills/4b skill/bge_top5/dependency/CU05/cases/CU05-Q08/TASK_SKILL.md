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

<trajectory_skill id="CU05-R02">


**Provisional Skill: Export Installation Dependency**  
The trajectory confirms that installing `export_ready` failed due to a missing prerequisite, as the candidate was voided (`candidate_voided`: true). This establishes that **`export_ready` requires at least one unmet dependency** (not explicitly identified in the evidence) to be installed prior to its installation.  

**Observed Rules**:  
- Installing `export_ready` is **not allowed without all prerequisites** being met.  
- The system **rules out** the possibility of installing `export_ready` independently of its dependencies.  

**Untested Possibility**:  
Whether `export_ready` depends on `font_ready` and `glyph_ready` (both of which were installed before the failed attempt) remains unverified. While these components were present, their sufficiency as prerequisites is not confirmed by the evidence.  

**Alternative Explanation**:  
The failure could result from a hidden dependency (e.g., `layout_ready` or `runtime_ready`, though `runtime_ready` was already present) or a system-level constraint not explicitly tied to the installed components. The evidence does not clarify the exact prerequisite, leaving the dependency unresolved.  

**Supported Action**:  
Install `export_ready` only after confirming all prerequisites (e.g., `font_ready`, `glyph_ready`, and any other untested dependencies) are explicitly met.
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