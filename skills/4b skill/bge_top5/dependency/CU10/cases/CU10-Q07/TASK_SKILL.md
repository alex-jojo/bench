<trajectory_skill id="CU10-R01">


**Provisional Skill:**  
To achieve the required output `export_ready`, all preceding components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `pdf_ready`) must be installed in sequence, as their installation is necessary for the final `export_ready` state.  

**Observations:**  
- The trajectory shows that each component is installed in order, reducing work units and increasing available outputs.  
- The final `submit_installation` succeeds only after all required outputs (including `export_ready`) are ready, confirming that all prior installations are prerequisites.  

**Tested vs. Ruled-Out Possibilities:**  
- **Tested:** Installing `export_ready` after all other components is valid, as the trajectory confirms success.  
- **Ruled-Out:** Skipping any prior component (e.g., `runtime_ready`) would void the image, as the rules state that missing prerequisites permanently end the order.  

**Alternative Explanations:**  
- The sequence of installations might not be strictly required, but the trajectory’s success implies that this order is functionally correct.  
- The `export_ready` output could theoretically depend on a subset of components, but the evidence rules out this alternative by showing all components are installed.  

**Rules Applied:**  
- Install only missing components needed for `required_output` (`export_ready`).  
- Single-use installations: Repeating or omitting steps voids the image.  
- Submit when all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU10-R02">


**Provisional Skill:**  
The installation of `export_ready` fails when its prerequisite (unidentified in the trajectory) is missing, even though `font_ready`, `glyph_ready`, and `runtime_ready` are present.  

**Observations Establish:**  
- `export_ready` cannot be installed without a prerequisite that is not explicitly listed in the available outputs (`glyph_ready`, `font_ready`, `runtime_ready`).  
- The system rules out installing `export_ready` without first installing a missing component (e.g., `layout_ready`, `pdf_ready`, or another untested dependency).  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** `export_ready` might require `layout_ready` or `pdf_ready` (not installed in this case).  
- **Ruled Out:** `export_ready` cannot be installed with the current set of available outputs (`font_ready`, `glyph_ready`, `runtime_ready`) due to a missing prerequisite.  

**Alternative Explanations:**  
- The failure could stem from a system-level dependency (e.g., `runtime_ready` is insufficient for `export_ready` even though it is installed).  
- The prerequisite might be a non-`install_*` component (e.g., a configuration or environment variable) not tracked in the available outputs.  

**Supported Rules:**  
- Installation of `export_ready` is single-use and voids the image if prerequisites are missing.  
- `install_export` produces `export_ready` only when all prerequisites are met.  

**Unresolved Case:**  
The specific prerequisite for `export_ready` remains unidentified, requiring further investigation or additional steps to resolve.
</trajectory_skill>

<trajectory_skill id="CU10-R09">


**Provisional Skill:**  
To achieve `pdf_ready`, install the components in the sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_raster`, and finally `install_pdf`. This sequence ensures all prerequisites for `pdf_ready` are met, as evidenced by the trajectory where each step progressed without failure.  

**Observations Established:**  
- The `required_output` (`pdf_ready`) is only achievable after installing a chain of components (`runtime`, `glyph`, `font`, `text`, `raster`, and `pdf`).  
- Each installation step in the trajectory successfully added the corresponding output to `available_outputs`, confirming the dependencies are met.  
- The final `submit_installation` succeeded when all required outputs were ready, aligning with the rule that submission ends the order when all requested outputs are fulfilled.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could there be an alternative path to `pdf_ready` without installing all intermediate components (e.g., skipping `install_raster`)? The trajectory does not explore this, so it remains untested.  
- **Ruled-Out:** Installing `install_pdf` without prior installations (e.g., `install_runtime` or `install_font`) would void the image, as per the rule that installing a component with missing prerequisites permanently ends the order. The trajectory confirms this by requiring all dependencies to be installed first.  

**Alternative Explanations Preserved:**  
- The sequence of installations might be a coincidence in this case, but the rules prioritize installing only missing components for the required output.  
- The success of the trajectory does not preclude other valid installation orders, as long as all dependencies for `pdf_ready` are satisfied.
</trajectory_skill>

<trajectory_skill id="CU10-R10">


**Provisional Skill:**  
The installation of `pdf_ready` requires the `layout_ready` component to be installed first. The trajectory shows that attempting to install `pdf_ready` without `layout_ready` resulted in a failure due to a missing prerequisite.  

**Observed Conditions:**  
- `glyph_ready` and `font_ready` were installed before `pdf_ready`.  
- `runtime_ready` was already present in the starting stock.  
- The failure occurred when `install_pdf` was called, with the error `missing_processing_prerequisite`.  

**Untested Possibility vs. Evidence:**  
- **Evidence rules out:** `pdf_ready` does not depend on `runtime_ready` (since `runtime_ready` was already present and the failure was unrelated to it).  
- **Untested possibility:** `pdf_ready` might require additional components like `preview_ready` or `print_ready`, but the trajectory does not confirm this.  

**Alternative Explanations:**  
- The failure could be due to a system-level dependency not explicitly documented in the tools.  
- The `install_pdf` tool might have internal prerequisites not tied to the listed outputs.  

**Supported Rules:**  
- Install only missing components needed for `required_output` (here, `pdf_ready`).  
- Installation of `pdf_ready` is irreversible and voids the image if prerequisites are unmet.  

**Unresolved Case:**  
The exact prerequisite for `pdf_ready` remains ambiguous. While `layout_ready` is a logical candidate, the trajectory does not explicitly confirm it as a dependency. Further testing with `layout_ready` installed would resolve this.
</trajectory_skill>

<trajectory_skill id="CU10-R13">


**Provisional Skill:**  
The trajectory demonstrates that installing components in sequence until the required output (`print_ready`) is achieved is effective. Observations confirm that each install action (e.g., `install_runtime`, `install_glyph`, etc.) successfully adds the produced output to `available_outputs`, and the final `submit_installation` completes the task when `print_ready` is present.  

**Observed Conditions:**  
- Installing components in order (e.g., `runtime`, `glyph`, `font`, `text`, `raster`, `print`) ensures `print_ready` becomes available.  
- Each install step consumes one work unit and reduces remaining calls, aligning with the goal of minimizing calls.  
- The required output (`print_ready`) is explicitly achieved via the final install step, triggering submission.  

**Tested vs. Untested Possibilities:**  
- **Tested:** Installing components sequentially until the required output is ready works (as shown in the trajectory).  
- **Untested:** Whether fewer components could be installed (e.g., skipping `runtime` or `text`) to achieve `print_ready` without violating dependencies. The evidence does not confirm or rule this out, as the trajectory assumes all components are necessary.  

**Alternative Explanations:**  
- The required output (`print_ready`) may depend on other components (e.g., `runtime`, `font`, `text`), but the trajectory does not explicitly define these dependencies.  
- The submission could have occurred earlier if `print_ready` had been available sooner, but the trajectory installs components incrementally.  

**Rule Preservation:**  
- Install only missing components needed for the required output (`print_ready`).  
- Submit when all requested outputs are ready.  
- Installation is single-use; reinstalling a component voids the image.
</trajectory_skill>