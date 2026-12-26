<trajectory_skill id="CU06-R04">


**Provisional Skill:**  
The trajectory confirms that installing `install_pdf` failed due to a missing prerequisite, despite `font_ready` being successfully achieved. The observed steps establish that `font_ready` is independently installable without relying on `pdf_ready` or other components like `text_ready` or `glyph_ready`. However, the failure to install `pdf` (due to an unlisted prerequisite) highlights an untested possibility: **whether `pdf_ready` requires a dependency not explicitly documented in the tool descriptions**.  

**Evidence rules out:**  
- `font_ready` is achievable independently (confirmed by step 2).  
- `pdf_ready` cannot be installed without a prerequisite (step 4 fails with `missing_processing_prerequisite`).  

**Unresolved case:**  
The failure to install `pdf` may stem from an undocumented dependency, but the task’s success (achieved `font_ready`) is not contingent on `pdf`. This leaves open the question of whether `pdf`’s installation requires a prerequisite not specified in the tool metadata.  

**Supported rules:**  
- Install only missing components needed for `required_output` (here, `font_ready`).  
- Installation of a component already ready or with missing prerequisites voids the image.  
- `submit_installation` is valid only when all requested outputs (e.g., `font_ready`) are ready.
</trajectory_skill>

<trajectory_skill id="CU06-R08">


**Provisional Skill:**  
The trajectory demonstrates that installing the `preview_ready` component in step 6 failed due to a missing prerequisite, despite `layout_ready` being successfully installed earlier. This failure rules out the possibility of installing `preview_ready` without its dependencies being met. However, the evidence does not specify which prerequisite was missing, leaving open the untested possibility that `preview_ready` depends on an unstated component (e.g., `print_ready` or `raster_ready`).  

**Observed Conditions:**  
- `layout_ready` was successfully installed (step 4), satisfying the required output.  
- Installing `preview_ready` (step 6) triggered a `candidate_void` error, indicating a missing prerequisite.  
- Other components (`glyph_ready`, `font_ready`, `text_ready`, `raster_ready`) were installed without failure, but their relevance to the required output (`layout_ready`) is unclear.  

**Unresolved Cases:**  
- The failure to install `preview_ready` does not confirm whether it depends on `layout_ready` (already installed) or another unstated component.  
- The instruction to install only missing components for `required_output` (`layout_ready`) may have been violated by installing extraneous components (e.g., `raster_ready`, `preview_ready`), though this was not explicitly prohibited.  

**Rule Applicability:**  
- **Installation Prerequisite Rule:** Installing a component without its prerequisites voids the image.  
- **Minimal Installation Rule:** Only missing components for the required output (`layout_ready`) should be installed.  

**Alternative Explanations:**  
- The `preview_ready` failure could result from a system-specific dependency not outlined in the tools.  
- The `candidate_void` error might reflect a tool-specific constraint, not a logical prerequisite.
</trajectory_skill>

<trajectory_skill id="CU06-R11">


**Provisional Skill:**  
The trajectory confirms that installing components in the order `install_runtime`, `install_glyph`, `install_font`, `install_screen`, and finally `install_preview` successfully achieves `preview_ready` when no initial outputs are available. This sequence aligns with the rule that independent installations may be reordered, and the required output is met via the `install_preview` tool.  

**Observed Conditions:**  
- All components (runtime, glyph, font, screen, preview) are installed sequentially, each time ensuring the prerequisite (component readiness) is met.  
- `preview_ready` is achieved after the final installation, validated by the `submit_installation` step.  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Un-tested:** Installing `install_preview` before `install_runtime` or other components might also work, as the rules permit reordering of independent installations.  
- **Ruled-Out:** Installing a component already in `available_outputs` (e.g., `runtime_ready` before `install_runtime`) would void the image, but this did not occur in the trajectory.  

**Alternative Explanations:**  
- The success depends on the specific order of installations, not inherent component dependencies.  
- The `submit_installation` step is valid only when all required outputs (e.g., `preview_ready`) are confirmed, which was met in this case.  

**Applicability:**  
This skill applies to work orders requiring `preview_ready` with no initial outputs, leveraging the allowed reordering of independent installations.
</trajectory_skill>

<trajectory_skill id="CU06-R12">


**Provisional Skill:**  
The trajectory demonstrates that installing the `preview_ready` component failed due to a missing prerequisite, as indicated by the `missing_processing_prerequisite` error. The observations confirm that `preview_ready` could not be installed in step 4, despite prior installations of `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready`.  

**Established Conditions:**  
- The `preview_ready` component requires at least one additional prerequisite (not explicitly listed in available_outputs) to be installed before it can be successfully installed.  
- The `install_preview` tool is supplier-locked and cannot be reattempted after a `candidate_void` due to the single-use rule.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested possibility:** The missing prerequisite for `preview_ready` could be a component like `layout_ready` or `pdf_ready`, which were not installed in this trajectory.  
- **Ruled-out explanation:** The failure is not due to insufficient work units (units remained at 7) or invalid action formatting, as the error explicitly states a prerequisite issue.  

**Alternative Explanations:**  
- The prerequisite for `preview_ready` might be a dependency not explicitly documented in the tool descriptions.  
- The failure could result from a system-level constraint (e.g., ordering of installations) rather than a missing component.  

**Supported Rule:**  
- **Single-use installation:** Installing a component (e.g., `preview_ready`) after a prerequisite failure voids the image and ends the order.  
- **Prerequisite dependency:** `preview_ready` cannot be installed without fulfilling all required dependencies, even if those dependencies are already present in the starting stock.  

**Unresolved Case:**  
The specific prerequisite for `preview_ready` remains unidentified, as no tool in the `available_outputs` list (e.g., `layout_ready`, `pdf_ready`) was installed in this trajectory.
</trajectory_skill>

<trajectory_skill id="CU06-R13">


**Provisional Skill:**  
To achieve the required output `print_ready`, install the components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, and finally `print`. This sequence ensures all prerequisites are met, allowing the final submission.  

**Observations Establish:**  
- Each component installation in the trajectory is successful (`processing_completed` status).  
- `print_ready` becomes available after installing `print` (step 7).  
- The submission step (step 8) confirms all requested outputs are ready, ending the work order.  

**Un-tested Possibility vs. Ruled Out:**  
- **Un-tested:** Could installing fewer components (e.g., skipping `runtime` or `font`) still achieve `print_ready`?  
- **Ruled Out:** The trajectory shows that all components in the sequence are necessary for success. Skipping any would void the image (per rules), as installation of a ready component or missing prerequisite permanently ends the order.  

**Alternative Explanations:**  
- The required output `print_ready` may depend on implicit dependencies (e.g., `runtime` for system stability).  
- The sequence of installations could be reordered legally, but the trajectory’s success suggests this specific order is validated.  

**Rules Applied:**  
- Install only missing components needed for `required_output` (`print_ready`).  
- Single-use installations: Reinstalling a ready component voids the image.  
- Submit when all requested outputs are ready.
</trajectory_skill>