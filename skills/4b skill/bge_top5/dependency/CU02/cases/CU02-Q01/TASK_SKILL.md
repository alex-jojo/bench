<trajectory_skill id="CU02-R01">


**Provisional Skill:**  
The trajectory establishes that installing components in the order `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and finally `install_export` ensures the `export_ready` output is achieved. This sequence leverages the dependency chain where each component's installation is prerequisite to the next, avoiding irreversible failures.  

**Observed Conditions:**  
- The required output `export_ready` is achieved only after installing all prior components, as the trajectory explicitly installs them in this order.  
- The `submit_installation` tool is used once all required outputs (only `export_ready`) are ready, confirming the final state.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Installing `export_ready` before other components (e.g., `install_pdf` or `install_layout`) would violate the single-use installation rule, as the trajectory shows `export_ready` is installed last.  
- **Untested:** Alternative sequences (e.g., installing `install_pdf` before `install_layout`) could theoretically work, but the evidence only confirms the observed order.  

**Alternative Explanations:**  
- The success of the trajectory may depend on the specific dependency rules not explicitly stated in the public context, such as implicit ordering constraints.  
- The `submit_installation` step could be valid even if other components were installed out of order, as long as `export_ready` is finalized.  

**Rules Preserved:**  
- Installation is single-use; reinstalling a ready component voids the image.  
- `submit_installation` is triggered only when all required outputs are ready.  
- Independent installations may be reordered, but the observed sequence is validated in this case.
</trajectory_skill>

<trajectory_skill id="CU02-R02">


**Provisional Skill:**  
The installation of `export_ready` failed due to a missing prerequisite, indicating that `install_export` requires components beyond `glyph_ready` and `raster_ready`. The evidence rules out the possibility that `export_ready` can be installed independently of other components, as the attempt to install `export` was voided.  

**Observed Conditions:**  
- After installing `glyph_ready` and `raster_ready`, the attempt to install `export` failed with a `missing_processing_prerequisite` error.  
- The available outputs at the time of the failed installation were `glyph_ready`, `raster_ready`, and `runtime_ready`.  
- The required output `export_ready` was not present in the available outputs before the failed attempt.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether `export_ready` can be installed without `layout_ready` or other unspecified dependencies.  
- **Ruled-Out:** The possibility that `export_ready` can be installed independently of `glyph_ready`, `raster_ready`, or other components, as the failed attempt confirms a prerequisite was unmet.  

**Alternative Explanations:**  
- The failure could stem from a missing prerequisite (e.g., `layout_ready` or `pdf_ready`) that was not installed.  
- The `install_export` tool may require a specific sequence or additional components not explicitly listed in the trajectory.  

**Supported Rules:**  
- `install_export` cannot be installed without all required prerequisites.  
- Installing a component that is already ready or with missing prerequisites voids the image.  
- The required output `export_ready` must be explicitly installed to fulfill the work order.  

**Unresolved Cases:**  
- The exact prerequisite(s) for `export_ready` are not fully identified in the trajectory.  
- The role of `runtime_ready` in enabling `export_ready` is not clarified.
</trajectory_skill>

<trajectory_skill id="CU02-R06">


**Provisional Skill:**  
The trajectory establishes that installing a component (e.g., `install_preview`) with unmet prerequisites voids the work image and ends the order, even if the required output (`glyph_ready`) is already achieved. The evidence rules out the possibility that `glyph_ready` was missing, as it was confirmed in available_outputs after step 4. An untested possibility is whether `install_preview` requires a prerequisite not explicitly listed in the tools or starting_stock.  

**Key Observations:**  
- `glyph_ready` was successfully installed and confirmed in available_outputs.  
- `install_preview` triggered a `candidate_void` failure, indicating a missing prerequisite for that component.  
- The work order ended due to the invalid installation, not the absence of `glyph_ready`.  

**Unresolved Case:**  
The failure during `install_preview` could stem from an unstated prerequisite (e.g., a dependency not listed in the tools or starting_stock), as the tools do not specify dependencies for `install_preview`. This remains untested and requires further investigation.  

**Rules Preserved:**  
- Installing a component with missing prerequisites voids the image.  
- `submit_installation` is only valid when all requested outputs (e.g., `glyph_ready`) are ready.  
- Independent installations (e.g., `install_raster`, `install_font`) are valid if they do not conflict with prerequisites.
</trajectory_skill>

<trajectory_skill id="CU02-R08">


**Provisional Skill:**  
The installation of the `layout_ready` component satisfies the required_output, but subsequent installations (e.g., `install_preview`) may trigger premature termination due to unmet prerequisites, even if the target output is already achieved.  

**Observed Conditions:**  
- `layout_ready` is confirmed in `available_outputs` after step 4, fulfilling the required_output.  
- The work order ends in step 6 due to `install_preview` failing with a "missing_processing_prerequisite," despite `layout_ready` being ready.  

**Untested Possibility vs. Evidence:**  
- **Untested:** `install_preview` might require a dependency (e.g., `print_ready` or `pdf_ready`) not explicitly stated in the rules, leading to its failure.  
- **Evidence-Ruled Out:** The failure is not due to `layout_ready` being uninstalled or missing, as it is explicitly present in `available_outputs` at step 4.  

**Alternative Explanations:**  
- The work order’s termination could result from the `install_preview` attempt violating the "single-use" rule, as it was installed after `layout_ready` was already ready.  
- The "missing_processing_prerequisite" error may stem from an unlisted dependency in the `install_preview` tool’s rules, not the target output.  

**Supported Rules:**  
- Submit when all requested outputs are ready (e.g., `layout_ready`).  
- Installing a component already ready voids the image, but this applies only if the prerequisite is missing, not if the target is met.
</trajectory_skill>

<trajectory_skill id="CU02-R11">


**Provisional Skill:**  
The required output `preview_ready` is achieved by installing the `install_preview` tool, as confirmed by the trajectory where `preview_ready` was added in step 7 and submission succeeded. Observations establish that installing the `preview` component alone suffices to meet the target, as no prerequisites for `preview_ready` were explicitly required in the steps.  

**Observed Conditions:**  
- The `preview_ready` output was added after installing `install_preview` (step 7).  
- All prior installations (`runtime`, `glyph`, `font`, etc.) were unnecessary for the required output, as the submission succeeded after installing `preview`.  
- The trajectory confirms that `preview_ready` is the sole output needed for the task.  

**Un-tested Possibility vs. Ruled-Out:**  
- **Un-tested:** Whether other components (e.g., `runtime`, `font`) are implicitly required for `preview_ready` in scenarios beyond this trajectory.  
- **Ruled-Out:** The need for prior installations (e.g., `runtime`, `glyph`) to enable `preview_ready`, as the required output was achieved without them.  

**Alternative Explanations:**  
- The sequence of installations may reflect redundant or parallel steps, but the required output was fulfilled by `install_preview` alone.  
- The submission success could be due to the presence of `preview_ready` regardless of other components, as per the task’s definition of "Deliver the workstation with Preview ready."  

**Key Rule:**  
Install only the components necessary for the required output (`preview_ready`), as the trajectory demonstrates that `install_preview` alone achieves the goal.
</trajectory_skill>