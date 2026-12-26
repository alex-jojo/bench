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

<trajectory_skill id="CU08-R06">


### Provisional Skill: Glyph Installation Prerequisites and Submission Timing

**Supported Rules & Observations:**
- **Glyph Installation Independence:** Installing `install_glyph` directly produces `glyph_ready` without requiring prior components (confirmed by step 1 success with only `runtime_ready` present initially).
- **Submission Timing:** Once `glyph_ready` is achieved (step 1), the work order's required_output is fulfilled. Continuing with unrelated installations (e.g., `install_font`, `install_print`) introduces unnecessary risks, as seen in the terminal failure when installing `print`.

**Applicability:**
- **Required Output Focus:** Only components necessary for `glyph_ready` (none, as it is self-contained) need installation. Subsequent steps (e.g., `install_font`, `install_print`) are irrelevant to the task and may trigger dependency failures (e.g., `install_print` failed due to unmet prerequisites, likely unrelated to `glyph_ready`).
- **Submission Triggers:** Submit immediately after achieving `glyph_ready` to avoid voiding the image via extraneous installations.

**Unresolved Cases:**
- **Dependency Ambiguity:** The failure of `install_print` suggests untested prerequisites (e.g., `layout_ready` or `raster_ready`), but these are unrelated to `glyph_ready`. Evidence does not confirm or rule out dependencies for `print_ready` in this context.
- **Resource Optimization:** While the trajectory used 5 steps, the optimal path would have been 2 steps: `install_glyph` + `submit_installation`.

**Alternative Explanations Preserved:**
- The `install_print` failure might stem from a missing dependency not related to `glyph_ready`, but this remains untested in this case.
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

<trajectory_skill id="CU08-R11">


### Provisional Skill: Preview Installation Dependency Chain

**Observed Rule:**  
To achieve `preview_ready`, installing `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `screen_ready` prior to `install_preview` is a viable sequence. The trajectory shows these components were installed in order, with `preview_ready` succeeding after all were present.

**Applicability:**  
This sequence worked for this task, but dependencies are not explicitly defined in the toolset. The order may be coincidental or reflect hidden prerequisites. Independent installations (e.g., `install_font` before `install_glyph`) were allowed, per the "reorderable" instruction.

**Unresolved Cases:**  
- **Untested Possibility:** Could `preview_ready` be installed without all prior components? (Not ruled out by this evidence.)  
- **Ruled Out:** Installing `preview_ready` before `runtime_ready` or `screen_ready` would likely fail (as seen in this case, where prior installation of these components was necessary).  

**Preserved Alternatives:**  
Other dependency orders or minimal installations (e.g., skipping `text_ready` or `glyph_ready`) remain untested. The evidence does not confirm or deny their validity.  

**Key Constraint:**  
Installation attempts must avoid redundant steps (e.g., reinstalling already-ready components) to prevent voiding the image.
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