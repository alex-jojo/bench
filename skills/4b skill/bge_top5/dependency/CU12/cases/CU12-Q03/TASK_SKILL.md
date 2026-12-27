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

<trajectory_skill id="CU12-R06">


**Provisional Skill:**  
The trajectory confirms that `glyph_ready` was successfully installed in step 1, as it appears in `available_outputs` after the first action. The work order’s required output (`glyph_ready`) is met, but the subsequent attempt to install `print_ready` in step 5 fails due to a missing prerequisite, causing the task to end with `task_success: false`.  

**Observed Conditions:**  
- `glyph_ready` is confirmed as installed and available.  
- `print_ready` installation fails with `missing_processing_prerequisite`, indicating a dependency not met (e.g., an unlisted component or a prerequisite from earlier steps).  
- `runtime_ready` is pre-installed and remains available throughout.  

**Untested Possibility vs. Evidence:**  
- **Rules out:** `print_ready` was not installed successfully (the work order ended due to failure).  
- **Untested:** The missing prerequisite for `print_ready` could be a component not listed in `available_outputs` (e.g., an unmentioned dependency) or a conflict with existing installed components.  

**Alternative Explanations:**  
- The `print_ready` failure might stem from a tool-specific constraint (e.g., insufficient work units or a misordered installation).  
- The task’s success (delivering `glyph_ready`) is independent of later steps, as the required output was already achieved.  

**Applicability:**  
This skill highlights that `glyph_ready` is reliably installable as a standalone component, while other installations (e.g., `print_ready`) require unverified dependencies. Future tasks must prioritize confirming prerequisites before attempting complex installations.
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