<trajectory_skill id="CU05-R01">


**Provisional Skill:**  
The trajectory demonstrates that installing components in the order of `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and finally `install_export` ensures the successful delivery of `export_ready` with minimal calls. This sequence aligns with the rule that all prerequisites for `export_ready` must be installed first, as evidenced by the cumulative availability of outputs after each step.  

**Observations:**  
- The `install_export` step is the final required action to achieve `export_ready`, confirmed by the terminal submission.  
- Each installation step reduces `work_units` and progresses toward the target output, with no irreversible failures.  
- The `submit_installation` tool is used only after all required outputs are ready, adhering to the "submit when every requested output is ready" rule.  

**Tested vs. Untested Possibilities:**  
- **Tested:** The sequence of installing components in the order listed (runtime → glyph → font → text → layout → pdf → export) reliably achieves `export_ready` without voiding the image.  
- **Untested:** Alternative sequences (e.g., skipping `install_runtime` or rearranging `install_text`/`install_layout`) could theoretically work, but the trajectory does not explore them. The rules do not explicitly require this order, leaving room for other valid paths.  

**Alternative Explanations:**  
- The success of the trajectory may depend on the specific dependencies between components, which are not fully specified in the rules.  
- The `export_ready` output might rely on a combination of components (e.g., `runtime`, `font`, `layout`) that are implicitly required but not explicitly stated in the task.  

**Rules Preserved:**  
- Installation is single-use and voids the image if a prerequisite is missing.  
- `submit_installation` is only valid when all requested outputs are ready.  
- Components are supplier-locked, so each must be installed exactly once.
</trajectory_skill>

<trajectory_skill id="CU05-R11">


**Provisional Skill:**  
The trajectory establishes that installing components in a specific sequence (runtime → glyph → font → text → raster → screen → preview) ensures the `preview_ready` output is achieved. Observations confirm that each installation step progresses the available_outputs list without voiding the image, as no prerequisites were missing. The final submission validates that all required components are installed in order, fulfilling the `preview_ready` target.  

**Observed Rules:**  
1. **Component Order Dependency:** Installing components in the sequence listed (runtime, glyph, font, text, raster, screen, preview) is effective for achieving `preview_ready`.  
2. **Single-Use Installation:** Installing a component when it is not already ready avoids voiding the image, as seen in all steps.  
3. **Submission Trigger:** Submission occurs only when all required outputs (including `preview_ready`) are explicitly ready, as confirmed by the final step.  

**Un-tested Possibility:**  
Could alternative component orders (e.g., installing `preview` earlier or omitting intermediate steps) still achieve `preview_ready` without voiding the image? The evidence does not address this, as the trajectory only shows one valid path.  

**Ruled Out Possibility:**  
Installing `preview` before its prerequisites (e.g., `runtime`, `glyph`, etc.) would void the image, as the trajectory shows no such attempt. The system enforces that prerequisites must be installed first to avoid irreversible failure.  

**Alternative Explanations:**  
- The sequence may not be the only valid path, but the trajectory’s success demonstrates one legal approach.  
- The required_output (`preview_ready`) could depend on other unobserved components not explicitly listed in the trajectory.  
- Work units and calls were managed efficiently, but this is not a rule but an observed outcome.
</trajectory_skill>

<trajectory_skill id="CU05-R12">


**Provisional Skill:**  
The trajectory demonstrates that installing the `preview_ready` component fails due to a missing prerequisite, despite the required output being explicitly targeted. The observations confirm that `install_preview` was attempted but voided (irreversible failure), indicating a dependency not met. The evidence rules out the possibility that `preview_ready` was already present (since the tool’s `produces` field explicitly states it is locked and requires installation).  

**Observed Conditions:**  
- `install_preview` failed with `missing_processing_prerequisite`, suggesting a dependency on an uninstalled component (e.g., `layout_ready` or `pdf_ready`, which are not explicitly mentioned in the trajectory).  
- `glyph_ready`, `font_ready`, and `text_ready` were installed, but these do not directly enable `preview_ready` per the tool definitions.  
- The starting stock included only `runtime_ready`, and no other components were pre-installed.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Whether `preview_ready` depends on a non-listed component (e.g., `layout_ready` or `pdf_ready`) not explicitly tied to the `install_preview` tool.  
- **Ruled-Out:** The failure is not due to `preview_ready` already being installed (as the tool’s `produces` field indicates it is locked and requires installation).  

**Alternative Explanations:**  
- The prerequisite could be a hidden dependency (e.g., `layout_ready`) not explicitly documented in the tool’s description.  
- The failure might stem from a system-level constraint (e.g., insufficient work units or resource conflicts) rather than a missing component.  

**Supported Rule:**  
Installing a component with unmet prerequisites voids the image and ends the order, as per the common instructions. The trajectory confirms this behavior for `install_preview`.
</trajectory_skill>

<trajectory_skill id="CU05-R16">


**Provisional Skill:**  
The trajectory demonstrates that installing non-essential components (e.g., `install_preview`) after the required output (`raster_ready`) is installed can trigger a failure due to unmet prerequisites, even if the target output is already achieved. This highlights the rule that **only components necessary for the required_output must be installed**, and **additional installations risk voiding the image if their dependencies are unmet**.

**Observed Conditions:**  
- The required output `raster_ready` was successfully installed (step 5).  
- The final step (`install_preview`) failed with a "missing_processing_prerequisite" error, ending the work order.  
- The starting stock included `runtime_ready`, but no other components were pre-installed.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could `install_preview` have been valid without prerequisites? The trajectory rules out this possibility, as the system voided the candidate during installation.  
- **Evidence-Ruled-Out:** Installing `preview_ready` was unnecessary after `raster_ready` was achieved, as the work order’s goal was complete.  

**Alternative Explanations:**  
- The failure might have been due to a system-specific dependency for `install_preview` not being met, even though the required output was fulfilled.  
- The work order could have been submitted earlier (after step 5) to avoid unnecessary installations.  

**Rules Preserved:**  
- Install only components needed for the required_output.  
- Installation of already-ready components or missing prerequisites voids the image.  
- Submit when all requested outputs are ready, even if additional installations are attempted.
</trajectory_skill>

<trajectory_skill id="CU05-R19">


**Provisional Skill:**  
The trajectory establishes that installing components in the sequence **runtime → glyph → font → text** is necessary to achieve **text_ready**, as each subsequent installation depends on prior ones being ready. The system enforces single-use installations, meaning reordering or skipping components voids the image.  

**Observed Conditions:**  
- **Installed components** are tracked in `available_outputs`, with each step confirming the success of the prior installation.  
- **text_ready** is only achieved after installing the **Text component** (step 4), which is the final required output.  
- **Submission** (step 5) occurs only when all requested outputs are ready, validating the sequence.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** Installing **text_ready** before **font_ready** or **glyph_ready** would fail, as the system enforces dependency chains (e.g., "font_ready" is required for "text_ready").  
- **Untested:** Reordering components (e.g., installing **font** before **glyph**) might still work if dependencies are met, but the trajectory does not explore this.  

**Alternative Explanations:**  
- The **runtime_ready** component may be a prerequisite for other tools, but its installation is not explicitly tied to the final output.  
- The **work_units** decrease with each installation, but the system allows submission even with remaining units, as long as required outputs are ready.  

**Supported Rules:**  
1. Components must be installed in a sequence that satisfies dependencies (e.g., **font** before **text**).  
2. Submission is valid only when all required outputs are ready, regardless of remaining work units.  
3. Single-use installations void the image if prerequisites are missing.  

**Unresolved Cases:**  
- Whether **runtime_ready** is a hidden dependency for other components (e.g., **pdf_ready** or **export_ready**) is not tested in this trajectory.  
- The role of **base_worksheets** or **release_candidates** in component availability remains unexplored.
</trajectory_skill>