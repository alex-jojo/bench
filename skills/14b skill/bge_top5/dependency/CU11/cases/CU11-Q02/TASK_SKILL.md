<trajectory_skill id="CU11-R01">


### Provisional Skill: Component Installation Sequence for Export Readiness

**Supported Rules & Observations:**  
- **Runtime Dependency:** Installing `install_runtime` first (as observed in the trajectory) is a supported step to establish foundational readiness. This aligns with the starting_stock condition of no pre-existing components.  
- **Sequential Installation:** The trajectory successfully installed `glyph`, `font`, `layout`, `pdf`, and `export` in sequence, suggesting these components may be prerequisites for `export_ready` (though dependencies are not explicitly defined in the rules).  
- **Submission Timing:** Submission (`submit_installation`) occurs only after all required outputs (including `export_ready`) are confirmed in `available_outputs`.  

**Applicability:**  
- Reuse existing outputs (e.g., `runtime_ready`) to avoid redundant installations.  
- Prioritize installing `export` last, as it was the final step in the successful trajectory.  

**Unresolved Cases & Alternatives:**  
- **Untested Possibilities:** The trajectory does not confirm whether reordering independent components (e.g., installing `font` before `glyph`) would succeed.  
- **Evidence-Ruled-Out Cases:** Installing `export` before other components (e.g., `layout` or `pdf`) is not tested here, but the trajectory’s success implies such an order might fail if dependencies exist.  

**Preserved Scope:**  
- Avoid installing components already present in `available_outputs` (e.g., re-installing `runtime` after it is ready).  
- Treat all installations as single-use actions with irreversible consequences if prerequisites are missing.  

This skill reflects the observed sequence but does not enforce strict dependencies beyond the example’s success.
</trajectory_skill>

<trajectory_skill id="CU11-R02">


### Provisional Skill: Export Dependency on Layout

**Observed Rule**:  
Installing `export_ready` requires `layout_ready` as a prerequisite. The attempt to install `install_export` failed with a "missing_processing_prerequisite" error after `font_ready` and `glyph_ready` were present but `layout_ready` was absent.

**Applicability**:  
- **Confirmed**: `export_ready` cannot be installed without first installing `layout_ready`.  
- **Untested**: Whether other components (e.g., `raster_ready`, `screen_ready`) might also be prerequisites for `export_ready` (not ruled out by this trajectory).  

**Unresolved Cases**:  
- The exact dependency graph for `export_ready` is not fully mapped (e.g., whether `layout_ready` alone is sufficient or if additional components are required).  
- Whether `layout_ready` itself has prerequisites (e.g., `runtime_ready` is already present, but others may be needed).  

**Preserved Alternatives**:  
- The failure does not rule out that `layout_ready` might be installable after `export_ready` (though this would contradict typical dependency logic).  
- The possibility that `layout_ready` was already present but not listed in `available_outputs` (though the trajectory shows no evidence of this).  

**Actionable Insight**:  
To fulfill `export_ready`, prioritize installing `layout_ready` before attempting `install_export`. Reuse existing `runtime_ready` where applicable.
</trajectory_skill>

<trajectory_skill id="CU11-R08">


### Provisional Skill: Layout Installation Prerequisites

**Supported Rules:**
- **Layout dependency chain:** Installing `layout_ready` requires prior installation of `glyph_ready`, `font_ready`, and `text_ready` (observed in steps 1–4). These components must be installed in sequence before `layout_ready` can be achieved.
- **Avoid redundant installations:** Installing components beyond the required output (e.g., `install_export` in step 6) risks voiding the image if prerequisites are unmet. The required output for this task was `layout_ready`, not `export_ready`.

**Applicability:**
- This skill applies to tasks where `layout_ready` is the sole required output. Install only `glyph`, `font`, and `text` as prerequisites. Do not install unrelated components like `export` unless explicitly required.

**Unresolved Cases:**
- The exact prerequisite for `install_export` (step 6) is untested. The failure to install it may stem from a missing dependency (e.g., `print_ready`, `preview_ready`, or another untested component). However, the evidence rules out that `layout_ready` alone satisfies `export`’s prerequisites.

**Alternative Explanations:**
- The `install_export` failure could be due to a missing component not listed in `available_outputs` (e.g., `print_ready`). However, the trajectory does not confirm this, so it remains an untested possibility.
</trajectory_skill>

<trajectory_skill id="CU11-R09">


### Provisional Skill: PDF Installation Dependencies

**Observed Conditions:**  
In the provided trajectory, `pdf_ready` was successfully installed after sequentially installing `runtime_ready`, `glyph_ready`, `font_ready`, and `layout_ready`. Each installation step added the corresponding output to `available_outputs` without voiding the image, suggesting these components were prerequisites for PDF installation in this case. The work order ended with successful submission after all required outputs were ready.

**Supported Rules:**  
- **Installation Order:** The sequence `install_runtime → install_glyph → install_font → install_layout → install_pdf` was valid and completed the task. This implies a possible dependency chain where `pdf_ready` requires prior installation of `runtime`, `glyph`, `font`, and `layout`.  
- **Resource Management:** The order minimized calls (6 steps) and preserved work units, aligning with the goal of using the fewest actions.

**Unresolved Cases & Alternatives:**  
- **Untested Possibilities:** The trajectory does not confirm whether `pdf_ready` could be installed independently or with a subset of the above components (e.g., skipping `glyph` or `layout`). These remain untested and could be valid in other scenarios.  
- **Alternative Dependencies:** The observed sequence might reflect a specific supplier configuration rather than universal dependencies. For example, `runtime_ready` could be a foundational requirement, but `glyph`/`font`/`layout` might be optional in other contexts.  

**Conclusion:**  
This instance supports installing `pdf_ready` after `runtime`, `glyph`, `font`, and `layout`, but does not establish these as universal prerequisites. Future tasks should test minimal required components for `pdf_ready` to distinguish between necessary dependencies and coincidental ordering.
</trajectory_skill>

<trajectory_skill id="CU11-R11">


### Provisional Skill: Preview Installation Sequence

**Supported Rules**  
- **Prerequisite Chain Inference**: The trajectory shows that installing `preview_ready` required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and `screen_ready` in sequence. This suggests a potential dependency chain where earlier components (Runtime, Glyph, Font, Layout, PDF, Screen) are prerequisites for Preview.  
- **Submission Timing**: Submission (`submit_installation`) was executed only after `preview_ready` was confirmed in `available_outputs`, aligning with the rule to submit when all requested outputs are ready.  

**Applicability**  
- This sequence applies to work orders requiring `preview_ready` when starting from a blank image (`starting_stock` contains no pre-installed components).  
- The order of installation may be reordered if independent legal installations are permitted, but the trajectory demonstrates one valid path.  

**Unresolved Cases**  
- **Untested Dependencies**: The evidence does not confirm whether all listed components (e.g., `pdf_ready`, `screen_ready`) are strictly required for `preview_ready` or if some could be omitted. Alternative explanations exist (e.g., `pdf_ready` might be unrelated to Preview).  
- **Resource Constraints**: The trajectory used 7 installation steps and 1 submission, but fewer steps might succeed if dependencies are not strictly linear.  

**Observations**  
- All installations in the sequence succeeded without voiding the image, confirming no conflicts in this case.  
- The final submission was accepted, validating the sequence achieved the goal.  

**Preserved Alternatives**  
- Other component orders or subsets might work if dependencies differ.  
- Reuse of `starting_stock` outputs (if present) could reduce steps.
</trajectory_skill>