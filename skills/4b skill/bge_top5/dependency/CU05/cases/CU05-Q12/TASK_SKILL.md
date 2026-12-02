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

<trajectory_skill id="CU05-R13">


**Provisional Skill:**  
To achieve `print_ready`, install the `print` component after installing `runtime`, `glyph`, `font`, `text`, and `raster`. These components are prerequisites for enabling the `print` functionality.  

**Observed Conditions:**  
- The trajectory confirms that `print_ready` is achieved by installing the `print` component (step 6).  
- All prior installations (`runtime`, `glyph`, `font`, `text`, `raster`) are completed before `print`, ensuring the required dependencies are met.  
- The submission (`submit_installation`) is successful, indicating all requested outputs (`print_ready`) are fulfilled.  

**Tested vs. Ruled-Out Possibilities:**  
- **Tested:** The sequence of installing `runtime`, `glyph`, `font`, `text`, `raster`, and `print` directly leads to `print_ready` (confirmed by the successful submission).  
- **Ruled-Out:** Alternative paths (e.g., skipping `raster` or `text`) would fail to meet the required output, as the trajectory shows these components are necessary for the `print` installation to succeed.  

**Alternative Explanations:**  
- The `print` component may depend on other tools (e.g., `runtime` or `raster`) to function, but the trajectory does not explicitly state this dependency.  
- The order of installation (e.g., `glyph` before `font`) could be a policy choice rather than a strict dependency, leaving room for other valid sequences.  

**Unresolved Cases:**  
- Whether `text` or `raster` are strictly required or if they could be omitted without affecting `print_ready` remains untested.  
- The role of `runtime` as a foundational component is inferred but not explicitly documented in the rules.
</trajectory_skill>

<trajectory_skill id="CU05-R14">


### Skill: Print Installation Dependency Resolution  
**Supported Rules**:  
- The required output `print_ready` must be achieved by installing the `print` component directly, as `install_print` produces `print_ready`.  
- Installing `install_export` fails when prerequisites (e.g., `layout_ready` or `pdf_ready`) are unmet, which are not required for `print_ready`.  
- `print_ready` is not dependent on `export_ready` or other components like `glyph_ready`, `font_ready`, or `raster_ready`.  

**Observed Conditions**:  
- The trajectory shows `install_export` failed due to a missing prerequisite (not explicitly identified in the tool descriptions).  
- `print_ready` was never installed, and the task ended with an invalid state.  

**Unresolved Cases**:  
- The failure of `install_export` could be due to an untested prerequisite (e.g., `layout_ready` or `pdf_ready`) not being installed, but these are not required for `print_ready`.  
- The system’s rules do not clarify whether `print_ready` depends on `export_ready` or other components, leaving ambiguity.  

**Alternative Explanation**:  
- The user’s attempt to install `export` was a misstep, as `print_ready` requires `install_print` rather than `install_export`. The failure of `install_export` does not invalidate the possibility of installing `print` directly.  

**Action**:  
Install `print` directly to achieve `print_ready`, avoiding unnecessary steps that risk voiding the image.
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