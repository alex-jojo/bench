<trajectory_skill id="CU04-R01">


### Provisional Skill: Export Installation Sequence

**Supported Rules & Observations**  
- **Dependency Inference**: The trajectory successfully installed `export_ready` only after sequentially installing `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready`. This suggests these components may be prerequisites for `export_ready`, though explicit dependencies are not documented in tool descriptions.  
- **Resource Management**: All installations consumed work units, and submission occurred only after all required outputs were ready. Reusing existing outputs (e.g., `runtime_ready`) was critical to avoid redundant installations.  
- **Submission Timing**: The work order ended with `submit_installation` after confirming `export_ready` and other outputs were available, aligning with the rule to submit when all requested outputs are ready.  

**Unresolved Cases**  
- **Alternative Orders**: The trajectory does not test whether components like `pdf_ready` or `layout_ready` could be omitted or reordered. For example, installing `export_ready` directly might fail if prerequisites are missing, but this was not tested here.  
- **Optional Components**: It is unclear if components like `glyph_ready` or `font_ready` are strictly necessary for `export_ready` or if they were installed as part of a broader workflow.  

**Preserved Explanations**  
- The observed sequence works for this case but may not be universally required. Future tasks should verify if skipping components (e.g., `pdf_ready`) or reordering installations (e.g., `layout_ready` before `font_ready`) would still achieve `export_ready`.  
- The absence of explicit dependencies in tool descriptions means inferred rules must remain provisional.
</trajectory_skill>

<trajectory_skill id="CU04-R04">


### Provisional Skill: Font Installation Prerequisites

**Observed Rules**:  
- Installing `font_ready` is feasible when `runtime_ready` is present (confirmed in step 2).  
- Installing components like `install_pdf` requires unmet prerequisites (e.g., missing dependencies such as `layout_ready` or `raster_ready`, inferred from the irreversible failure in step 4).  

**Applicability**:  
- **Supported**: Font installation succeeds if `runtime_ready` is already present (as in this case).  
- **Unresolved**: The exact prerequisites for `install_pdf` are unspecified in the tool descriptions, leading to an untested assumption about its dependencies.  

**Unresolved Cases**:  
- The failure to install `pdf_ready` could be due to missing dependencies (e.g., `layout`, `raster`) or an unnecessary installation step. The evidence rules out installing `pdf` without its prerequisites but does not confirm whether other components (e.g., `layout`) would resolve this.  

**Alternative Explanations**:  
- The `install_pdf` attempt may have been irrelevant to the task goal (`font_ready`), suggesting the user could have submitted after step 2.  
- Prerequisite dependencies for components are not explicitly documented, requiring further testing to validate assumptions.  

**Preserved Inputs**:  
- `runtime_ready` is a necessary base for installations (confirmed in starting_stock).  
- Independent steps (e.g., `install_glyph`, `install_text`) do not interfere with Font installation.  

**Goal Scope**:  
- Focus on delivering `font_ready` requires avoiding unnecessary installations (e.g., `pdf`) that risk voiding the image.
</trajectory_skill>

<trajectory_skill id="CU04-R08">


### Provisional Skill: Dependency-Driven Installation Order for Layout

**Supported Rules:**
- **Prerequisite Chain Inference:** The `layout_ready` component depends on `glyph_ready`, `font_ready`, and `text_ready` being installed in sequence. Observations show these were installed in steps 1–3, enabling `layout_ready` in step 4.
- **Submission Timing:** Once `layout_ready` is achieved (step 4), the work order should be submitted immediately to avoid unnecessary installations. Delaying submission led to an invalid `install_export` attempt (step 6), which failed due to an untested prerequisite (likely `export` requiring `layout_ready` but also other unmet dependencies).

**Unresolved Cases:**
- **Untested Possibility:** The `export` component might require additional prerequisites beyond `layout_ready` (e.g., `runtime_ready` and `screen_ready`), but this was not validated in this trajectory.
- **Evidence-Ruled-Out:** Installing components beyond `layout_ready` (e.g., `screen`, `export`) is unnecessary for the task and risks voiding the image if prerequisites are unmet. The failure in step 6 confirms this risk.

**Alternative Explanations Preserved:**
- The `layout_ready` installation might have implicit dependencies not explicitly listed in the tool descriptions.
- The `missing_processing_prerequisite` error during `install_export` could stem from a missing component (e.g., `raster_ready`) or a resource constraint (e.g., insufficient work units).
</trajectory_skill>

<trajectory_skill id="CU04-R11">


### Provisional Skill: Preview Installation Prerequisites

**Observed Conditions:**  
In the trajectory, `preview_ready` was achieved after sequentially installing `runtime_ready`, `glyph_ready`, and `screen_ready` before `preview_ready`. The submission succeeded only after all four components were installed, suggesting a dependency chain where `preview_ready` requires prior installation of `runtime`, `glyph`, and `screen`.

**Supported Rules:**  
- **Prerequisite Dependency:** To install `preview_ready`, the components `runtime`, `glyph`, and `screen` must be installed first. This is inferred from the successful sequence of installations and the terminal submission.  
- **Single-Use Installation:** Installing any component twice or installing `preview` without its prerequisites would void the image, as per the rules.  

**Unresolved Cases:**  
- **Alternative Explanations:** The observed sequence may not reflect strict dependencies but rather a coincidental order. For example, `preview` might not require `glyph` or `screen` if installed independently.  
- **Untested Possibilities:** Installing `preview` directly without prior components (e.g., if `runtime`, `glyph`, and `screen` are not prerequisites) remains untested in this case.  

**Applicability:**  
This skill applies to tasks requiring `preview_ready` when the initial state lacks all components. It prioritizes installing `runtime`, `glyph`, and `screen` first, but alternative paths (e.g., skipping non-critical components) should be tested in future instances.  

**Preserved Inputs/Operations:**  
- Reuse `runtime_ready`, `glyph_ready`, and `screen_ready` if already present.  
- Submit only when `preview_ready` is confirmed.
</trajectory_skill>

<trajectory_skill id="CU04-R12">


### Provisional Skill: Preview Installation Dependency Check

**Observed Conditions:**  
- Installing `preview_ready` failed with `missing_processing_prerequisite` after installing `glyph_ready`, `font_ready`, and `text_ready` on a base image containing `runtime_ready`.  
- The trajectory confirms that `preview_ready` cannot be installed directly when `runtime_ready` is present but other prerequisites (unspecified in the tool descriptions) are absent.  

**Supported Rules:**  
- **Dependency Inference:** `preview_ready` requires components beyond `runtime_ready` (e.g., `layout_ready` or others not explicitly named in the toolchain).  
- **Installation Validity:** Installing a component with unmet prerequisites voids the image, even if partial dependencies (like `runtime_ready`) are satisfied.  

**Unresolved Cases:**  
- The exact prerequisites for `preview_ready` are not documented in the tool descriptions. Alternative explanations include missing components like `layout_ready` or `screen_ready`, which were not tested in this trajectory.  

**Actionable Insight:**  
To install `preview_ready` successfully, verify that all implicit prerequisites (e.g., `layout_ready`) are present before attempting installation. Reordering steps to address dependencies first may resolve the failure.
</trajectory_skill>