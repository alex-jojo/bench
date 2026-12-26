<trajectory_skill id="CU01-R01">


**Provisional Skill:**  
To achieve the required output `export_ready`, all preceding components (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`) must be installed in sequence before `export`, as their installation enables the final step.  

**Observations Establish:**  
- Installing components in the order `runtime → glyph → font → text → layout → pdf → export` ensures `export_ready` is achieved.  
- Each installation step reduces work units and increases available outputs, confirming the dependency chain.  
- The final submission is successful, validating that all components are installed before the required output.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Alternative installation orders (e.g., skipping `pdf` before `export`) might still work if dependencies are not strictly enforced.  
- **Ruled Out:** Installing `export` without prior components (e.g., `runtime` or `glyph`) would fail, as the trajectory shows `export_ready` is only achieved after all preceding components are installed.  

**Alternative Explanations:**  
- The required output `export_ready` may depend on a hidden dependency chain, not explicitly stated in the rules.  
- The order of installations could be influenced by system-specific constraints, not strictly enforced by the common instructions.
</trajectory_skill>

<trajectory_skill id="CU01-R02">


**Provisional Skill:**  
The trajectory establishes that installing the `export_ready` component failed due to a missing prerequisite, despite `runtime_ready` being pre-installed. The observed steps confirm that `glyph_ready` and `raster_ready` were successfully installed, but `export_ready` could not be installed without additional dependencies.  

**Observed Conditions:**  
- `runtime_ready` is pre-installed (starting stock).  
- `glyph_ready` and `raster_ready` were installed in sequence.  
- `export_ready` installation was attempted but voided due to a missing prerequisite.  

**Unverified Possibility vs. Evidence:**  
- **Evidence rules out:** `export_ready` can be installed independently of `glyph_ready` or `raster_ready` (the failure occurred after installing these, not before).  
- **Untested possibility:** The missing prerequisite could be a component not installed (e.g., `layout_ready`, `font_ready`, or `text_ready`), but this remains unconfirmed by the trajectory.  

**Alternative Explanations:**  
- The failure may stem from a system-level dependency (e.g., `layout_ready` or `font_ready`) not being installed, even though these are not explicitly mentioned in the steps.  
- The `export_ready` installation might require a specific order of components (e.g., `layout_ready` must be installed before `export_ready`).  

**Supported Rule:**  
Installing a component with missing prerequisites voids the image and ends the order. This is confirmed by the `candidate_void` status in the final step.  

**Unresolved Case:**  
The exact prerequisite for `export_ready` remains unidentified, as the trajectory does not explicitly list it. Further steps would need to test additional components (e.g., `layout_ready`, `font_ready`) to resolve the dependency.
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

<trajectory_skill id="CU01-R14">


**Provisional Skill:**  
The trajectory demonstrates that installing non-essential components (e.g., `install_export`) can trigger failures due to missing prerequisites, even if the required output (`print_ready`) is not directly addressed. The observations confirm that `print_ready` was not achieved, as the required component (`print`) was never installed.  

**Observed Conditions:**  
- `runtime_ready` was pre-installed.  
- `glyph_ready`, `raster_ready`, `font_ready`, and `text_ready` were successfully installed.  
- `install_export` failed with a `missing_processing_prerequisite` error, indicating a dependency not met.  
- The required output `print_ready` was never installed, leading to task failure.  

**Distinguished Possibilities:**  
- **Rules Out:** Installing `export_ready` is unnecessary for achieving `print_ready`, as the required output depends on `print` (not `export`).  
- **Untested:** Whether other components (e.g., `install_layout`, `install_pdf`) could indirectly enable `print_ready` without explicitly installing `print`.  

**Alternative Explanations:**  
- The failure could result from a missing prerequisite for `install_export` (e.g., `layout_ready` or `pdf_ready`), but the trajectory does not confirm this.  
- The task failure may also stem from a misalignment between the required output (`print_ready`) and the installed components, as `print` was never explicitly installed.  

**Key Takeaway:**  
The required output `print_ready` depends on installing the `print` component, not other exports. Installing non-essential components risks voiding the work order due to unmet prerequisites.
</trajectory_skill>