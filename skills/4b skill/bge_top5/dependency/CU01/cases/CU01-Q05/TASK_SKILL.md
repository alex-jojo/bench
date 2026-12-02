<trajectory_skill id="CU01-R06">


**Provisional Skill:**  
The trajectory demonstrates that installing the `install_preview` tool results in a failure due to a missing prerequisite, even though the required output (`glyph_ready`) was successfully achieved earlier. The evidence rules out the possibility of a work-unit shortage (as units were available) or an already-ready component (as `preview_ready` was not pre-installed). The untested possibility is that `install_preview` depends on an unstated prerequisite not captured in the available outputs or starting stock.  

**Observed Conditions:**  
- `glyph_ready` was successfully installed in step 1, meeting the required output.  
- `install_preview` in step 5 triggered a `missing_processing_prerequisite` error, ending the work order.  
- Available outputs after step 4 included `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, and `text_ready`, but `preview_ready` was not present.  

**Distinguished Possibilities:**  
- **Ruled Out:** The failure was not caused by insufficient work units (units remained >0) or an already-ready component (preview was not pre-installed).  
- **Untested:** The missing prerequisite for `install_preview` could involve an unstated dependency (e.g., a missing tool or output not listed in the available_outputs).  

**Unresolved Case:**  
The exact prerequisite for `install_preview` remains unclear, as the trajectory does not specify its dependencies, and the failure occurred after all other required outputs were met.
</trajectory_skill>

<trajectory_skill id="CU01-R07">


**Provisional Skill:**  
Installing the required components in sequence (runtime, glyph, font, text, layout) ensures the successful submission of the work order when the target output is `layout_ready`.  

**Observations Establish:**  
- Each installation step (`install_runtime`, `install_glyph`, etc.) is successful and does not void the image.  
- The final `submit_installation` is accepted, confirming all required outputs (`layout_ready`) are present.  
- The initial state has no ready components, and the required output is achieved through sequential installation.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative component orders (e.g., installing `install_layout` before `install_text`) still achieve the target? The evidence does not test this, as the trajectory followed a specific sequence.  
- **Ruled-Out:** Installing a component already ready (e.g., `runtime_ready` again) would void the image, but this did not occur here.  

**Alternative Explanations:**  
- The success depends on the correct sequence of installations, not just the presence of `layout_ready`.  
- The supplier-locked nature of components ensures no duplicates, but the trajectory confirms all required components are installed once.  

**Applicability:**  
This skill applies to work orders requiring `layout_ready` as the target output, assuming sequential installation of prerequisite components is valid. However, the rules allow reordering of independent installations, so this is not an absolute rule.
</trajectory_skill>

<trajectory_skill id="CU01-R08">


**Provisional Skill:**  
The trajectory establishes that installing the `install_preview` tool in step 6 failed due to a missing prerequisite, voiding the candidate and ending the work order. This confirms that **Preview installation requires an unobserved prerequisite** not met in this instance.  

**Observed Conditions:**  
- `layout_ready` was successfully installed (step 4), meeting the required output.  
- `install_preview` failed with `missing_processing_prerequisite`, indicating a dependency not explicitly defined in the tools or starting stock.  
- The system enforces single-use installation: attempting to install a component (even if already ready) voids the image if prerequisites are unmet.  

**Un tested possibility vs. ruled-out case:**  
- **Ruled out:** `install_preview` can be installed independently of other components (e.g., no hidden dependencies).  
- **Un tested:** The failure might stem from a non-technical issue (e.g., resource constraints) rather than a missing prerequisite, though the system’s feedback explicitly ties it to a prerequisite.  

**Alternative explanations preserved:**  
- The prerequisite for `install_preview` could be a missing component (e.g., `print_ready` or `raster_ready`) not explicitly stated in the tools.  
- The voided candidate might result from a system error, not a logical dependency.  

**Supported rules:**  
1. Installation of a component voids the image if it is already ready or lacks prerequisites.  
2. `submit_installation` is only valid when all requested outputs (e.g., `layout_ready`) are ready.  
3. Each component is supplier-locked, requiring explicit installation.
</trajectory_skill>

<trajectory_skill id="CU01-R12">


**Skill Output:**  
The trajectory demonstrates that installing the `preview_ready` component requires unmet prerequisites, as evidenced by the `candidate_void` outcome when `install_preview` was attempted. The available outputs after step 3 (`font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`) do not include `preview_ready`, and the failure reason explicitly states a missing prerequisite.  

**Rules Established:**  
1. **Dependency Requirement:** Installing `preview_ready` necessitates additional components beyond those explicitly listed in the starting stock or previously installed (e.g., `layout_ready` or `pdf_ready`, though not observed here).  
2. **Single-Use Installation:** Attempting to install a component when prerequisites are unmet voids the image and ends the order, even if the component is not already ready.  

**Unresolved Cases:**  
- The specific prerequisite(s) required for `preview_ready` remain unidentified in this instance.  
- Whether `preview_ready` can be achieved through alternative pathways (e.g., reordering independent installations) is untested.  

**Alternative Explanations:**  
- The failure could result from a missing prerequisite not explicitly tied to `preview_ready` (e.g., a hidden dependency in the workflow).  
- The `candidate_void` might have been triggered by an unrelated system constraint, though the feedback explicitly cites a missing prerequisite.  

**Provisional Skill:**  
Install `preview_ready` only after all required prerequisites (e.g., `layout_ready`, `pdf_ready`, or other unobserved components) are explicitly installed, as unmet dependencies will void the image and terminate the order.
</trajectory_skill>

<trajectory_skill id="CU01-R13">


**Provisional Skill:**  
To achieve `print_ready`, install the components in the sequence: `install_runtime`, `install_glyph`, `install_raster`, then `install_print`. This sequence ensures all prerequisites for `print_ready` are met, as observed in the trajectory.  

**Observations:**  
- The trajectory confirms that installing `runtime`, `glyph`, `raster`, and `print` in this order leads to `print_ready` being available.  
- Each installation step reduces work units and adds the respective output to `available_outputs`, validating the necessity of each component.  
- The final `submit_installation` action succeeds when all required outputs are ready, aligning with the rule to submit only when requested outputs are fulfilled.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The observed sequence of installations directly results in `print_ready` being achieved.  
- **Untested:** Alternative installation orders (e.g., `install_glyph` before `install_runtime`) are not ruled out. The evidence does not confirm or deny whether such reordering would also work, as the trajectory only shows one valid path.  

**Alternative Explanations:**  
- The dependency chain for `print_ready` might implicitly require `runtime`, `glyph`, and `raster`, but the trajectory does not explicitly state these dependencies.  
- The success of the submission could depend on the availability of work units and the order of installations, which the trajectory confirms but does not explicitly define as rules.  

**Rules Preserved:**  
- Install only missing components needed for `required_output` (`print_ready`).  
- Submit when all requested outputs are ready.  
- Installation is single-use; reinstalling a component voids the image.
</trajectory_skill>