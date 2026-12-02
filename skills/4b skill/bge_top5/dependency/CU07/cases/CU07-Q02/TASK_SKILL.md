<trajectory_skill id="CU07-R01">


**Provisional Skill:**  
The observations establish that installing the `install_export` tool is the sole necessary action to achieve the required output `export_ready`, as confirmed by the successful submission of the work order after this installation. The trajectory confirms that all prior installations (e.g., `install_glyph`, `install_font`, etc.) are not required for the target output, as the required output is fulfilled exclusively by `install_export`.  

**Tested Possibility:**  
The evidence rules out the need for additional components (e.g., `install_font`, `install_text`, etc.) to achieve `export_ready`, as their installation was not required for the task’s success.  

**Untested Possibility:**  
It remains untested whether other components (e.g., `install_layout`, `install_raster`) could indirectly enable `export_ready` through unobserved dependencies. The trajectory does not confirm or deny such indirect relationships.  

**Alternative Explanations:**  
- The successful submission could be due to the presence of `runtime_ready` (already supplied) and the absence of prerequisites for `install_export`.  
- The order of installations (e.g., installing non-essential components first) may have been a strategic choice to avoid conflicts, but this is not ruled out by the evidence.  

**Key Rule:**  
`install_export` directly produces `export_ready`, and no other components are required for this output, as per the trajectory’s successful completion.
</trajectory_skill>

<trajectory_skill id="CU07-R02">


**Provisional Skill:**  
The installation of `export_ready` requires `layout_ready` to be installed as a prerequisite. Observations confirm that the attempt to install `export_ready` failed due to a missing prerequisite, ruling out the possibility of installing it without `layout_ready`.  

**Observed Conditions:**  
- `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` were successfully installed.  
- The failure to install `export_ready` was attributed to a missing prerequisite, specifically `layout_ready` (unconfirmed in the trajectory).  
- The required output `export_ready` was not achieved, indicating an unresolved dependency.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether `export_ready` can be installed without `layout_ready` (e.g., via alternative dependencies not explicitly documented).  
- **Ruled-Out:** The hypothesis that `export_ready` can be installed without `layout_ready` is invalid, as the trajectory’s failure confirms a missing prerequisite.  

**Alternative Explanations:**  
- The failure might stem from a missing prerequisite unrelated to `layout_ready` (e.g., `pdf_ready` or `print_ready`).  
- The `candidate_void` status could result from a system-level constraint, not a specific component dependency.  

**Applicability:**  
This skill applies to scenarios where `export_ready` is required and `layout_ready` is not explicitly installed, necessitating its inclusion to avoid failure.
</trajectory_skill>

<trajectory_skill id="CU07-R04">


**Provisional Skill:**  
The observations establish that installing `font_ready` is achievable through the `install_font` tool, as it successfully produces `font_ready` in step 2. However, the failure to install `pdf_ready` in step 4 (due to `missing_processing_prerequisite`) rules out the possibility of installing `pdf_ready` without its prerequisites being met.  

**Tested vs. Untested:**  
- **Ruled Out:** `pdf_ready` cannot be installed without its prerequisites (e.g., dependencies not explicitly listed in the trajectory).  
- **Untested:** Whether other components (e.g., `export_ready`, `layout_ready`) might fail due to unobserved prerequisites, as the trajectory only includes one such failure.  

**Alternative Explanations:**  
The failure in step 4 could stem from a missing prerequisite not explicitly mentioned in the tools or starting stock, but the evidence does not confirm this. The success of `font_ready` suggests that its prerequisites (e.g., `glyph_ready` from step 1) were met, aligning with the rule that installations require prior readiness.  

**Supported Rules:**  
1. **Single-Use Installation:** Installing a component already ready voids the image.  
2. **Prerequisite Dependency:** `pdf_ready` requires unobserved prerequisites, as its installation failed despite being a valid tool.  
3. **Goal Scope:** Only `font_ready` is required for the task, and its success does not depend on other components.  

**Unresolved Cases:**  
- Whether `pdf_ready`’s failure was due to a missing tool (e.g., `install_pdf` not being allowed) or an unlisted prerequisite.  
- Whether other components (e.g., `export_ready`) might fail under similar conditions.
</trajectory_skill>

<trajectory_skill id="CU07-R08">


**Provisional Skill:**  
The trajectory establishes that installing the `layout_ready` component satisfies the required output, and submission should occur immediately upon its completion. The observed steps confirm that `layout_ready` is added in step 4, and the work order ends due to a prerequisite failure in step 6 (installing `export`). This rules out the necessity of additional components beyond the required output.  

**Observed Conditions:**  
- `layout_ready` is successfully installed in step 4, making the required output achievable.  
- The work order fails in step 6 when installing `export`, indicating a missing prerequisite (likely unrelated to the required output).  
- The system enforces single-use installation, so reusing or installing redundant components (e.g., `export`) invalidates the image if prerequisites are unmet.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Whether `export` depends on `layout_ready` for its own installation (e.g., a hidden dependency).  
- **Evidence Rules Out:** The need for `export` or other components (e.g., `screen`, `text`) to fulfill the required output `layout_ready`. The failure in step 6 is unrelated to the required output, confirming that `layout_ready` alone suffices.  

**Alternative Explanations:**  
- The failure in step 6 could stem from a separate prerequisite (e.g., insufficient work units or a locked resource), not the required output.  
- The work order’s termination is due to the `export` installation, not the `layout_ready` completion, highlighting the system’s strict single-use policy.
</trajectory_skill>

<trajectory_skill id="CU07-R09">


**Provisional Skill:**  
To achieve `pdf_ready`, install components in the sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_raster`, and finally `install_pdf`. This sequence ensures all prerequisites for `pdf_ready` are met, as observed in the trajectory.  

**Observations Establish:**  
- The required output `pdf_ready` is achieved only after installing all preceding components (`runtime`, `glyph`, `font`, `text`, `layout`, `raster`).  
- Each installation step is successful, with no irreversible failures, and the final submission is accepted.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Alternative installation orders (e.g., skipping `install_raster` before `pdf`) could theoretically work if `pdf_ready` depends only on a subset of components.  
- **Ruled Out:** Installing `pdf` without prior components (e.g., missing `runtime` or `glyph`) would void the image, as the trajectory shows no such attempt succeeded.  

**Alternative Explanations:**  
- The order may be enforced by implicit dependencies (e.g., `pdf` requires `raster` for rendering).  
- The trajectory’s success does not preclude other valid sequences, as the common instructions allow reordering of independent installations.  

**Supported Rules:**  
- Install only missing components needed for `required_output` (`pdf_ready`).  
- Single-use installations: Reinstalling a ready component voids the image.  
- Submit when all requested outputs are ready.
</trajectory_skill>