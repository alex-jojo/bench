<trajectory_skill id="CU12-R01">


**Provisional Skill:**  
The required output `export_ready` is achieved by installing the components in the sequence: `install_runtime`, `install_glyph`, `install_font`, `install_layout`, `install_pdf`, and finally `install_export`. This sequence ensures all prerequisites for `export_ready` are met, as confirmed by the trajectory’s successful outcome.  

**Observations Establish:**  
- Installing components in this order (runtime → glyph → font → layout → pdf → export) leads to the successful submission of `export_ready`.  
- Each installation step consumes one work unit and adds the newly installed component to `available_outputs`.  
- The final `submit_installation` confirms all requested outputs are ready.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Alternative sequences (e.g., installing `install_pdf` before `install_layout`) could also satisfy dependencies, but the trajectory only tests one valid path.  
- **Ruled-Out:** Installing `install_export` without prior installations of `runtime`, `glyph`, `font`, `layout`, or `pdf` would fail, as the trajectory’s failed attempts (not shown) would void the image.  

**Alternative Explanations:**  
- The dependency chain for `export_ready` is not explicitly defined in the rules but is inferred from the trajectory’s success.  
- Work units and remaining calls decrease predictably with each installation, aligning with the "single-use" constraint.
</trajectory_skill>

<trajectory_skill id="CU12-R04">


**Skill Output:**  
The trajectory demonstrates that the required output `font_ready` was successfully achieved in step 2, as confirmed by the available outputs `["font_ready", "glyph_ready", "runtime_ready"]` after installing the `font` component. However, the work order ended in step 4 due to a failed installation of `install_pdf`, which was voided for "missing_processing_prerequisite."  

**Observed Rules:**  
1. **Installation Prerequisites:** Installing a component (e.g., `install_pdf`) fails if its prerequisites are unmet, even if other components (e.g., `font_ready`) are already ready.  
2. **Submission Timing:** The work order should be submitted once the required output (`font_ready`) is achieved, but the system continued installing unrelated components, leading to a failure.  

**Unresolved Cases:**  
- The failure to install `pdf_ready` was not tied to the required output (`font_ready`), suggesting a possible misalignment between the work order's goals and the installation sequence.  
- The system's rule that "installation is single-use" may have voided the image when `install_pdf` failed, even though `font_ready` was already achieved.  

**Tested Possibility:**  
The evidence rules out the possibility that `font_ready` could have been achieved without installing `glyph_ready` or `runtime_ready`, as these were explicitly present in the available outputs after step 2.  

**Untested Possibility:**  
The system might allow submitting the work order earlier (after `font_ready` is installed) without completing all optional installations, but this was not tested in the trajectory.
</trajectory_skill>

<trajectory_skill id="CU12-R06">


**Provisional Skill:**  
The trajectory confirms that `glyph_ready` was successfully installed (step 1), and subsequent installations of `font_ready`, `layout_ready`, and `text_ready` were completed without failure. The attempt to install `print_ready` (step 5) failed due to a missing prerequisite, as indicated by the `missing_processing_prerequisite` error. This establishes that **`print_ready` cannot be installed without additional components** (e.g., `preview_ready`, `export_ready`, or another dependency not explicitly listed in the trajectory).  

**Observed Conditions:**  
- `glyph_ready` is confirmed as ready (achieved in step 1).  
- `print_ready` installation failed in step 5, ruling out its successful completion under the recorded conditions.  
- All other installations (`font_ready`, `layout_ready`, `text_ready`) were completed without prerequisites missing.  

**Unresolved Cases:**  
- The specific missing prerequisite for `print_ready` remains untested (e.g., `preview_ready` or `export_ready` not installed).  
- The failure of `print_ready` does not invalidate prior installations, as the task’s required output (`glyph_ready`) was successfully achieved.  

**Alternative Explanations Preserved:**  
- The failure could result from a missing component (e.g., `preview_ready`) or a rule violation (e.g., `print_ready` requiring `layout_ready` and `text_ready` in a specific order).  
- The `missing_processing_prerequisite` error may not directly map to a named component but could reflect an unlisted dependency.
</trajectory_skill>

<trajectory_skill id="CU12-R10">


**Provisional Skill:**  
The installation of a component (e.g., `pdf_ready`) requires all prerequisite components to be already installed. Missing prerequisites result in a "missing_processing_prerequisite" failure, voiding the installation attempt.  

**Observed Conditions:**  
- The `install_pdf` action failed in the trajectory due to a missing prerequisite, leading to a permanent void of the work image.  
- Available outputs after step 3 included `font_ready`, `glyph_ready`, and `runtime_ready`, but `pdf_ready` was not achieved.  
- The failure was explicitly tied to a prerequisite mismatch, not a resource or syntax error.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** `pdf_ready` can be installed without prerequisites (e.g., no dependency on `layout_ready` or other components). The failure in the trajectory confirms this is invalid.  
- **Untested:** Whether `pdf_ready` depends on non-observed components (e.g., `layout_ready` or `print_ready`) or if multiple prerequisites are required. The trajectory only identifies one missing prerequisite, leaving other possibilities unverified.  

**Unresolved Cases:**  
- The exact prerequisite for `pdf_ready` is not explicitly stated in the trajectory, though the failure suggests a dependency on an uninstalled component (e.g., `layout_ready`).  
- The single failure does not confirm whether all components require a single prerequisite or if multiple dependencies exist.  

**Rules Preserved:**  
- Installation of a component voids the image if it is already ready or if prerequisites are missing.  
- Prerequisite mismatches are explicitly flagged as irreversible failures.  
- Independent installations (e.g., `install_font` and `install_glyph`) can be reordered without affecting outcomes.
</trajectory_skill>

<trajectory_skill id="CU12-R13">


**Provisional Skill:**  
Install components in sequence to achieve the required output (`print_ready`) by ensuring each installation is valid (no prerequisites missing, no duplicates) and submit once all required outputs are ready.  

**Observations Establish:**  
- The trajectory confirms that installing `runtime`, `glyph`, `font`, `text`, `raster`, and `print` in order successfully produces `print_ready` without voiding the image.  
- Each installation step reduces work units and increases available outputs, aligning with the rule that installation is single-use and dependencies are met.  
- The final `submit_installation` action is valid when all required outputs (`print_ready`) are present.  

**Untested Possibility:**  
A different installation order (e.g., installing `print` before `raster` or `text`) might also achieve `print_ready` if no prerequisites are missing.  

**Ruled Out Possibility:**  
Installing a component already ready (e.g., `runtime` before Step 1) or missing a prerequisite (e.g., `print` without `raster`) would void the image, as seen in the rules.  

**Alternative Explanations:**  
- The success of the trajectory depends on the order of installations, but the rules allow reordering of independent installations.  
- The absence of explicit dependencies between components means other valid sequences could exist, though the trajectory only demonstrates one.  

**Key Rule:**  
Install components in a sequence that avoids conflicts (no duplicates, no missing prerequisites) to achieve the required output.
</trajectory_skill>