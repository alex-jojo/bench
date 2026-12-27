<trajectory_skill id="CU12-R01">


**Provisional Skill:**  
The trajectory establishes that installing components in the sequence `install_runtime`, `install_glyph`, `install_font`, `install_layout`, `install_pdf`, and finally `install_export` ensures the `export_ready` output is achieved. This sequence aligns with the required output and avoids irreversible failures by installing prerequisites incrementally.  

**Observed Conditions:**  
- The required output (`export_ready`) is only achieved after all preceding components are installed, as evidenced by the final step.  
- Each installation step reduces `work_units` and increases `available_outputs`, confirming the incremental progress toward the goal.  
- The submission occurs only after all requested outputs (including `export_ready`) are ready, adhering to the "submit when every requested output is ready" rule.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Installing `export_ready` before `pdf_ready` or other components (e.g., `install_export` first) could be invalid, as the trajectory shows that prerequisites (like `pdf_ready`) must be installed first to avoid voiding the image. However, this is not confirmed by the evidence, as the trajectory does not test such an order.  
- **Ruled-Out:** Installing a component that is already ready (e.g., `runtime_ready` before step 1) would void the image, but the trajectory avoids this by installing components in a new order each time.  

**Alternative Explanations:**  
- The required output (`export_ready`) may depend on a hidden dependency chain (e.g., `pdf_ready` being a prerequisite for `export_ready`), but this is not explicitly stated in the rules.  
- The sequence of installations could be reordered legally if dependencies were known, but the trajectory assumes a specific order based on the starting_stock and available_outputs.  

**Conclusion:**  
The observed steps confirm that installing components in the specified order achieves the goal, but alternative sequences remain untested. The evidence rules out invalid installations (e.g., installing a ready component) but does not confirm or deny other valid orders.
</trajectory_skill>

<trajectory_skill id="CU12-R02">


**Provisional Skill:**  
The trajectory demonstrates that installing the `install_export` component failed due to a missing prerequisite, as indicated by the `missing_processing_prerequisite` error. Observations confirm that after installing `glyph_ready` and `font_ready`, the `install_export` attempt was invalid.  

**Established Conditions:**  
- The `export_ready` component cannot be installed without a prerequisite that is not present in the available outputs (`glyph_ready`, `font_ready`, `runtime_ready`).  
- The `install_export` tool is supplier-locked and requires prior installation of unspecified dependencies (e.g., `layout_ready`, `pdf_ready`, or other unobserved components).  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** The `install_export` might depend on a component (e.g., `layout_ready`) not explicitly listed in the available outputs, which could be resolved by installing it.  
- **Ruled-Out:** The `export_ready` is not dependent on `glyph_ready` or `font_ready` alone, as their installation did not enable `export_ready`.  

**Alternative Explanations:**  
- The failure could stem from a system-level constraint (e.g., work units exhausted, or a prerequisite not tracked in the available outputs).  
- The `install_export` tool might have a hidden dependency not explicitly documented in the tool description.  

**Resolution Path:**  
Install missing prerequisites (e.g., `layout_ready`, `pdf_ready`) before attempting `install_export` to satisfy the required dependencies.
</trajectory_skill>

<trajectory_skill id="CU12-R11">


**Provisional Skill:**  
To achieve `preview_ready`, install components in the sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_raster`, `install_screen`, and finally `install_preview`. This order ensures all prerequisites are met, enabling the final submission.  

**Observations:**  
- The trajectory confirms that installing components in this specific sequence (runtime → glyph → font → text → raster → screen → preview) successfully achieves `preview_ready` with no irreversible failures.  
- Each installation step increments available_outputs, validating the cumulative dependency chain.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Installing `preview` without prior components (e.g., skipping `install_runtime` or `install_glyph`) would fail, as the trajectory shows `preview_ready` is only achieved after all preceding components are installed.  
- **Untested:** Alternative sequences (e.g., installing `install_preview` earlier or omitting `install_raster`) may work, but the trajectory does not confirm this. The evidence only validates the observed order as a valid path.  

**Alternative Explanations:**  
- The success of the trajectory could depend on the specific component dependencies not explicitly stated in the rules. For example, `install_runtime` might be a prerequisite for `install_glyph`, though this is not explicitly defined in the tool descriptions.  
- The order of installations might be influenced by resource constraints (e.g., work units) or hidden dependencies not captured in the provided rules.
</trajectory_skill>

<trajectory_skill id="CU12-R13">


**Provisional Skill:**  
To achieve `print_ready`, install the components in the sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_raster`, then `install_print`. This sequence ensures all prerequisites for `print_ready` are met, as evidenced by the successful submission in the trajectory.  

**Observations Establish:**  
- Installing components in the specified order leads to `print_ready` being available.  
- Each installation step increments available outputs and reduces work units, confirming no irreversible failures.  
- The final `submit_installation` is accepted, validating that all required outputs are ready.  

**Untested Possibility vs. Ruled Out:**  
- **Ruled Out:** Installing `print_ready` without prior installation of `runtime`, `glyph`, `font`, `text`, or `raster` would fail, as the trajectory shows these components are prerequisites.  
- **Untested:** Whether alternative sequences (e.g., installing `install_print` earlier) could work remains unverified. The trajectory’s success depends on the observed order, but no evidence rules out other valid paths.  

**Alternative Explanations:**  
- The required `print_ready` may depend on the installed components, but the trajectory does not explicitly define dependencies.  
- The sequence could be a coincidence, though the consistent success of the steps suggests a functional dependency.
</trajectory_skill>

<trajectory_skill id="CU12-R14">


**Skill Output:**  
The trajectory establishes that installing `print_ready` failed due to a missing prerequisite, despite all other components (glyph_ready, font_ready, layout_ready, text_ready, runtime_ready) being installed. The evidence rules out the possibility of `print_ready` being achievable without additional prerequisites, as the system explicitly marked the installation as invalid (`candidate_voided: true`).  

**Untested possibility:**  
Whether `print_ready` requires a prerequisite not explicitly listed in the available_outputs (e.g., an uninstalled component like `raster_ready` or `preview_ready`) remains unresolved.  

**Supported rules:**  
1. **Single-use installation:** Installing a component without prerequisites voids the image and ends the order.  
2. **Prerequisite dependency:** `print_ready` requires at least one uninstalled component (not identified in the trajectory).  
3. **No redundant installations:** Only missing components for `required_output` (`print_ready`) should be installed.  

**Alternative explanations preserved:**  
- The failure could stem from a system-level dependency not captured in the available_outputs.  
- The prerequisite might be a non-component resource (e.g., work units, release candidates) not tracked in the trajectory.  

**Conclusion:**  
The task failed due to an unmet prerequisite for `print_ready`, highlighting the need to verify all dependencies before installation.
</trajectory_skill>