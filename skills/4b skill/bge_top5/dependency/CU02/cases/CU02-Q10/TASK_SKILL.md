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

<trajectory_skill id="CU02-R12">


**Provisional Skill:**  
The installation of `preview_ready` requires that certain prerequisites (not explicitly identified in the trajectory) are met. The observations confirm that installing `preview_ready` failed due to a missing processing prerequisite, ruling out the possibility of installing it independently of other components.  

**Observed Conditions:**  
- After installing `glyph_ready`, `font_ready`, and `text_ready`, the attempt to install `preview_ready` resulted in a `candidate_void` with an irreversible failure.  
- The available outputs at the time of the failed attempt included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but `preview_ready` was not achieved.  
- The system enforces that installing a component with missing prerequisites voids the image and ends the order.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** The specific prerequisite for `preview_ready` (e.g., `layout_ready`, `raster_ready`, or another component) remains unidentified.  
- **Ruled Out:** `preview_ready` cannot be installed independently of other components, as the trajectory explicitly failed when attempting to install it without prior dependencies.  

**Alternative Explanations:**  
- The failure may stem from a missing prerequisite not listed in the available outputs (e.g., `layout_ready` or `pdf_ready`).  
- The system’s validation rules may require a dependency chain (e.g., `text_ready` → `preview_ready`) that was not fully satisfied.  

**Key Rule:**  
Installing a component with unmet prerequisites permanently voids the image, regardless of whether the prerequisite is explicitly listed in `starting_stock`.
</trajectory_skill>