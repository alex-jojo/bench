<trajectory_skill id="CU05-R03">


**Provisional Skill:**  
Install the `font_ready` component via `install_font` when the required output is `font_ready`.  

**Observations Establish:**  
- The trajectory confirms that installing `install_font` (Font component) directly leads to the required output `font_ready` being available.  
- The sequence of installing `install_runtime`, `install_glyph`, and `install_font` was successful, with all steps marked as `processing_completed` and the final submission accepted.  
- The `available_outputs` after `install_font` include `font_ready`, `glyph_ready`, and `runtime_ready`, indicating these components are now ready.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether installing non-font components (e.g., `runtime`, `glyph`) is necessary for `font_ready` to be valid. The trajectory shows success with these steps, but the common instructions specify installing only missing components for the required output. This suggests these installations may be redundant or part of an unverified dependency chain.  
- **Ruled-Out:** Installing a component already ready (e.g., `runtime_ready` in prior steps) would void the image, but the trajectory shows no such violations.  

**Alternative Explanations:**  
- The order of installations (e.g., `runtime` first) may be arbitrary, as independent legal installations can be reordered.  
- The success of the task could depend on the availability of other components (e.g., `runtime` or `glyph`) even if they are not explicitly required, though this is not confirmed by the evidence.  

**Key Rule:**  
Install `install_font` to achieve `font_ready` when it is the required output, ensuring no unnecessary components are installed beyond what is needed.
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

<trajectory_skill id="CU05-R10">


**Provisional Skill:**  
The installation of `pdf_ready` requires prerequisites beyond `glyph_ready` and `font_ready`, as installing these two components alone does not suffice to satisfy the "missing processing prerequisite" error when attempting `install_pdf`.  

**Observed Conditions:**  
- `glyph_ready` and `font_ready` are installed and available.  
- `runtime_ready` is pre-existing (from `starting_stock`).  
- `install_pdf` fails with `candidate_void` due to a missing prerequisite, despite all explicitly installed components being present.  

**Tested Possibility (Ruled Out):**  
Installing `glyph_ready` and `font_ready` is sufficient to enable `pdf_ready`, as these components are explicitly installed and available in the trajectory.  

**Untested Possibility:**  
A hidden prerequisite (e.g., a dependency chain, system state, or unlisted component) is required for `pdf_ready`, which is not identified in the trajectory. This could include a missing intermediate output, a required tool, or a conditional state not captured in the available outputs.  

**Alternative Explanations:**  
- The failure might stem from a system-level constraint (e.g., insufficient work units, incorrect order of installations).  
- The "missing processing prerequisite" could refer to a non-component dependency (e.g., a configuration step or environmental condition).  

**Rule Applicability:**  
- `install_pdf` is single-use and voids the image if prerequisites are unmet, even if components are installed.  
- `required_output` (`pdf_ready`) depends on unobserved factors beyond the explicitly installed components.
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