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

<trajectory_skill id="CU12-R09">


**Provisional Skill:**  
To achieve `pdf_ready`, install `runtime`, `glyph`, `font`, `layout`, and `pdf` in sequence, as these components are prerequisites for the final output.  

**Observations Establish:**  
- The trajectory confirms that installing `runtime`, `glyph`, `font`, and `layout` first enables the successful installation of `pdf_ready` (observed in step 5).  
- The submission step (step 6) validates that all required outputs (`pdf_ready`) are met, confirming the sequence is valid.  

**Untested Possibility vs. Ruled Out:**  
- **Ruled Out:** Installing `pdf` without prior installation of `runtime`, `glyph`, `font`, or `layout` would fail (as seen in the trajectory’s single valid path).  
- **Untested:** Alternative component orders (e.g., `font` before `glyph`) or omitting one of the intermediate components might work in other cases, but the evidence here only supports the observed sequence.  

**Alternative Explanations:**  
- The dependency chain (`runtime → glyph → font → layout → pdf`) may be enforced by the system’s rules, but the trajectory does not explicitly define these dependencies.  
- The success of the submission could also depend on work units and call counts, which were preserved throughout the steps.  

**Rules Applicable:**  
- Install only missing components needed for `required_output` (`pdf_ready`).  
- Installation is single-use; reinstalling a ready component voids the image.  
- Submit when all requested outputs are ready.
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

<trajectory_skill id="CU12-R12">


**Provisional Skill:**  
The trajectory demonstrates that installing the `preview_ready` component failed due to a missing prerequisite, as indicated by the `missing_processing_prerequisite` error. The observations confirm that the system rules out the possibility of installing `preview_ready` without fulfilling its dependencies, which are not explicitly identified in the available outputs.  

**Observed Conditions:**  
- After installing `glyph_ready`, `font_ready`, and `text_ready`, the available outputs include these and `runtime_ready`.  
- Attempting to install `preview_ready` resulted in a `candidate_void` with `irreversible_failure`, suggesting a prerequisite (e.g., `layout_ready` or another component) was unmet.  
- The system enforces that installing a component with missing prerequisites voids the image, terminating the work order.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled-Out:** `preview_ready` can be installed without prerequisites (e.g., relying solely on `runtime_ready`).  
- **Untested:** The missing prerequisite could be a component not listed in available outputs (e.g., `layout_ready`), or an unaccounted dependency in the system’s rules.  

**Alternative Explanations:**  
- The failure might stem from a system-level constraint (e.g., `preview_ready` requires a specific order of installations not observed).  
- The `missing_processing_prerequisite` could refer to an internal dependency not explicitly tied to the listed components.  

**Next Steps:**  
Verify if `layout_ready` or another component is required for `preview_ready` via inspection or additional installations.
</trajectory_skill>