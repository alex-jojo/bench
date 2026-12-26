<trajectory_skill id="CU08-R01">


### Provisional Skill: Export Component Installation

**Supported Rules:**
- To achieve `export_ready`, the **Export** component must be installed. This is confirmed by the trajectory, where installing `install_export` produced `export_ready` and allowed successful submission.
- The initial state included `runtime_ready`, but no other components were pre-installed. The trajectory installed additional components (`glyph`, `font`, `text`, etc.) before `export`, but these were not explicitly required for `export_ready` based on the provided rules. Their inclusion may be due to implicit dependencies or redundant steps.

**Applicability:**
- This skill applies when the **required output is `export_ready`** and the initial state contains `runtime_ready` (or equivalent base infrastructure). Install `export` directly if no other prerequisites are explicitly stated.

**Unresolved Cases:**
- **Untested Possibility:** The trajectory installed multiple components before `export`. It is unclear if these were prerequisites for `export` or if they could have been omitted. The rules do not specify dependencies between components, so their necessity remains unproven.
- **Evidence-Ruled Out:** Installing `export` directly without prior steps (e.g., skipping `glyph`, `font`, etc.) was not tested in this trajectory. However, the rules do not prohibit this, so it remains a valid alternative.

**Observations:**
- The trajectory successfully installed `export` after other components, but this does not establish a mandatory sequence. A single example (this trajectory) cannot confirm that all prior components are required for `export_ready`.
- The submission succeeded only after `export_ready` was achieved, confirming that installing `export` is sufficient for the task. Other components may have been installed for unrelated reasons or as part of a broader workflow not tied to this specific goal.
</trajectory_skill>

<trajectory_skill id="CU08-R02">


### Provisional Skill: Export Installation Prerequisite Dependency

**Supported Rules:**
- **Export dependency:** Installing `install_export` requires a prerequisite not satisfied by the current available outputs (`font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`). The failure (`missing_processing_prerequisite`) confirms that `export_ready` cannot be installed without additional dependencies beyond those explicitly listed in `starting_stock` or installed via intermediate steps.
- **Observation validity:** The trajectory confirms that even after installing `font` and `text`, `export` remains un-installable, ruling out the possibility that these components alone satisfy its prerequisites.

**Unresolved Cases:**
- **Untested possibilities:** The specific missing prerequisite for `export_ready` is not identified (e.g., `layout_ready`, `raster_ready`, or another component). Alternative dependencies or installation orders (e.g., installing `layout` first) remain untested in this case.
- **Alternative explanations:** The failure could stem from a missing component not installed (e.g., `layout`), a resource constraint (e.g., insufficient `work_units`), or an implicit dependency chain not captured in the provided tool descriptions.

**Applicability:**
- This rule applies to scenarios where `export_ready` is required, and the current available outputs do not include its implicit prerequisites. Future tasks should prioritize identifying and installing missing dependencies before attempting `install_export`.
</trajectory_skill>

<trajectory_skill id="CU08-R04">


### Provisional Skill: Font Installation Dependency

**Supported Rules:**
- **Font Installation Validity:** Installing `install_font` successfully produces `font_ready` when `runtime_ready` is already present (as in starting_stock). This step is valid and contributes directly to the required output `font_ready`.
- **Irreversible Failure Condition:** Attempting to install a component with missing prerequisites (e.g., `install_pdf` without required dependencies) voids the work image and ends the order. This was observed when `install_pdf` failed due to `missing_processing_prerequisite`.

**Applicability:**
- **Confirmed Path:** The trajectory confirms that `install_font` can be executed safely after `runtime_ready` is available, fulfilling the task "Deliver the workstation with Font ready for use."
- **Unresolved Dependencies:** The failure of `install_pdf` highlights that other components may require untested prerequisites (e.g., `layout_ready`, `raster_ready`). These are not ruled out but remain unverified in this case.

**Alternative Explanations:**
- The `missing_processing_prerequisite` for `install_pdf` could stem from uninstalled dependencies (e.g., `layout`, `raster`) or a missing `runtime` update. However, since the task did not require `pdf_ready`, this remains an unresolved edge case for other workflows. 

**Observations:**
- Steps 1–3 (installing `glyph`, `font`, `text`) did not trigger voids, confirming independent legality of these installations when prerequisites are met.
- The terminal failure in Step 4 does not invalidate prior correct steps but underscores the need to avoid untested dependencies.
</trajectory_skill>

<trajectory_skill id="CU08-R08">


### Provisional Skill: Layout Installation Prerequisites

**Observed Conditions**  
- The task required `layout_ready`, which was successfully achieved by installing `install_layout` after `install_glyph`, `install_font`, and `install_text`.  
- Installing `install_export` after `layout_ready` triggered a `missing_processing_prerequisite` error, voiding the image.  
- All prior installations (Glyph, Font, Text, Layout, Screen) completed without error, confirming their prerequisites were met.  

**Supported Rules**  
- **Dependency Chain**: `layout_ready` depends on `glyph_ready`, `font_ready`, and `text_ready` (as they were installed before Layout).  
- **Installation Order**: Components like `screen_ready` and `export_ready` may require additional prerequisites not explicitly tested here.  

**Unresolved Cases**  
- **Untested Possibility**: `install_export` might require a prerequisite not installed (e.g., `print_ready` or `raster_ready`), though this is not confirmed by the evidence.  
- **Evidence-Ruled Out**: The failure of `install_export` does not invalidate the dependency chain for `layout_ready` (which was successfully completed).  

**Alternative Explanations**  
- The `missing_processing_prerequisite` for `install_export` could stem from an uninstalled dependency (e.g., `print_ready`) or a system-specific rule not captured in the trajectory.  
- The task’s required output (`layout_ready`) was met, but the unnecessary attempt to install `export_ready` introduced an invalid step.  

**Preserved Guidance**  
- Install only components required for the target output (`layout_ready` in this case).  
- Avoid speculative installations (e.g., `export_ready`) unless prerequisites are explicitly confirmed via `inspect`.
</trajectory_skill>

<trajectory_skill id="CU08-R15">


### Provisional Skill: Raster Installation Workflow

**Observed Rule:**  
To achieve `raster_ready`, installing the `install_raster` component is necessary. The trajectory shows that after installing prerequisites like `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`, the Raster component was successfully installed and submitted.

**Applicability:**  
- **Confirmed Requirement:** The final step to deliver `raster_ready` requires installing the Raster component.  
- **Unconfirmed Dependencies:** The prior installation of `runtime`, `glyph`, `font`, `text`, and `layout` components may be prerequisites or part of a broader workflow, but this trajectory does not rule out the possibility of skipping them (e.g., if they are not strictly required for Raster).  

**Unresolved Cases:**  
- Whether the intermediate components (`runtime`, `glyph`, etc.) are mandatory for Raster installation or merely coincidental in this instance.  
- If alternative installation orders (e.g., skipping some components) could also achieve `raster_ready` without voiding the image.  

**Preserved Explanations:**  
- The trajectory does not confirm that the intermediate components are prerequisites for Raster. Their inclusion may be due to independent requirements or a specific supplier configuration.  
- A single example cannot establish universal dependencies, so alternative workflows remain possible.  

**Action Guidance:**  
Install `raster_ready` directly if no prior dependencies are explicitly required. If intermediate components are part of a known dependency chain, install them first. Always inspect available outputs to avoid redundant or invalid installations.
</trajectory_skill>