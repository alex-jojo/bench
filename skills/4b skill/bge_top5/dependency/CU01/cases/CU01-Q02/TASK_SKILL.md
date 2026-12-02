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

<trajectory_skill id="CU01-R19">


**Provisional Skill:**  
To achieve `text_ready`, install the `runtime`, `glyph`, `font`, and `text` components in sequence. This sequence ensures all prerequisites are met, allowing `text_ready` to be finalized without voiding the image.  

**Observations:**  
- The trajectory successfully installs `runtime`, `glyph`, `font`, and `text` in order, with each step confirmed as `processing_completed`.  
- After installing `text`, `text_ready` appears in `available_outputs`, enabling `submit_installation` to finalize the work order.  
- The final submission is accepted (`publication_accepted`), confirming `text_ready` is delivered.  

**Tested vs. Untested Possibilities:**  
- **Tested:** Installing `runtime`, `glyph`, `font`, and `text` in sequence works (as shown in the trajectory).  
- **Untested:** Alternative orders (e.g., `font` before `runtime`) might also work, but the evidence only confirms this specific sequence.  

**Alternative Explanations:**  
- The `text` component may not depend on others, but the trajectory’s steps (including `runtime`, `glyph`, and `font`) are likely required to avoid voiding the image.  
- The required output `text_ready` might implicitly depend on these components, even if not explicitly stated in rules.  

**Rules Preserved:**  
- Install only missing components for `required_output` (`text_ready`).  
- Single-use installations: Voiding occurs only if a component is already ready or prerequisites are missing.  
- Submit when all requested outputs are ready.
</trajectory_skill>