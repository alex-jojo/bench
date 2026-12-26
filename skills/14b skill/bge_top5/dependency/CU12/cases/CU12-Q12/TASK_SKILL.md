<trajectory_skill id="CU12-R06">


### Provisional Skill: Glyph Installation Prerequisites

**Observed Rules**:  
- Installing `glyph_ready` is feasible when `runtime_ready` is already present (as in the starting stock).  
- Sequential installation of `font_ready`, `layout_ready`, and `text_ready` does not trigger immediate failures, suggesting these components may not depend on each other or `glyph_ready` directly.  
- Installing `print_ready` fails with a "missing_processing_prerequisite" error after `glyph_ready`, `font_ready`, `layout_ready`, and `text_ready` are present. This indicates a dependency for `print_ready` is unmet, though the specific missing prerequisite is not identified in the trajectory.  

**Applicability**:  
- Prioritize installing `runtime_ready` first, as it is a foundational component for other installations.  
- Avoid installing `print_ready` until all potential prerequisites (e.g., `raster_ready`, `export_ready`, or other untested components) are confirmed as ready.  

**Unresolved Cases**:  
- The exact prerequisite for `print_ready` is unknown. The failure could stem from missing dependencies (e.g., `raster_ready` or `export_ready`) or an installation order conflict.  
- Alternative explanations include:  
  - `print_ready` requiring a specific combination of components (e.g., `layout_ready` + `text_ready` + `font_ready` + `glyph_ready` + `runtime_ready` + an uninstalled component).  
  - A hidden dependency on a component not listed in `starting_stock` or `available_outputs`.  

**Preserved Inputs**:  
- `runtime_ready` is a confirmed prerequisite for `glyph_ready`.  
- Independent installations (e.g., `font_ready`, `layout_ready`) are allowed but may interact with later steps.  

**Goal Scope**:  
- Focus on delivering `glyph_ready` while avoiding irreversible failures. If `print_ready` is required, validate its prerequisites explicitly before installation.
</trajectory_skill>

<trajectory_skill id="CU12-R08">


### Provisional Skill: Layout Installation Prerequisites

**Supported Rules:**  
- Installing the `Layout` component produces `layout_ready` when prerequisites are met.  
- The `Layout` component can be installed independently if its prerequisites are satisfied (e.g., `runtime_ready` was already present in `starting_stock`).  

**Applicability:**  
- To achieve `layout_ready`, install `Layout` after ensuring `runtime_ready` is available.  
- Avoid installing components with unmet prerequisites (e.g., `Preview` failed due to missing dependencies not listed in `available_outputs`).  

**Unresolved Cases:**  
- Dependencies for `Preview` (or other components) are not explicitly documented in the tool descriptions.  
- The system’s failure to accept partial success (e.g., `layout_ready` achieved but `Preview` installation failed) suggests all installation attempts must succeed for task success.  

**Observations:**  
- Steps 1–4 confirmed `layout_ready` could be achieved via `install_layout` after `glyph`, `font`, and `text` were installed.  
- Step 6 failed because `install_preview` attempted to run without its prerequisites (e.g., `raster_ready` or `export_ready` may have been missing).  

**Alternative Explanations:**  
- The task might have succeeded if `submit_installation` was called after step 4 (when `layout_ready` was achieved), avoiding the failed `Preview` installation.  
- `Preview`’s prerequisites are not listed in the tool descriptions, so their existence remains untested.
</trajectory_skill>

<trajectory_skill id="CU12-R11">


### Provisional Skill: Preview Installation Dependency Chain

**Supported Rules:**
- To achieve `preview_ready`, installing `runtime_ready` must precede `preview_ready` installation (observed in step 1 → step 7).
- `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, and `screen_ready` are non-conflicting prerequisites that can be installed in parallel or sequentially before `preview_ready` (observed in steps 2–6 → step 7).

**Applicability:**
- This sequence assumes no hidden dependencies beyond those explicitly tested here. The order of installing `glyph`, `font`, `text`, `raster`, and `screen` appears flexible, as their installation did not trigger failures.

**Unresolved Cases:**
- **Untested Possibility:** Could `preview_ready` be installed without all of `glyph`, `font`, `text`, `raster`, or `screen`? The evidence does not rule this out.
- **Evidence-Ruled-Out Case:** Installing `preview_ready` without first installing `runtime_ready` would fail (per step 1’s necessity for `runtime_ready`).

**Preserved Alternatives:**
- Other dependency orders (e.g., `install_screen` before `install_raster`) may work, as the trajectory shows independent legal installations can be reordered.
</trajectory_skill>

<trajectory_skill id="CU12-R12">


### Provisional Skill: Preview Installation Prerequisite Check

**Observations:**  
- Installing `preview_ready` failed with a "missing_processing_prerequisite" error after successfully installing `glyph_ready`, `font_ready`, and `text_ready`.  
- The starting stock included `runtime_ready`, and no other components were pre-installed.  
- The work order ended irreversibly when `install_preview` was attempted, indicating a dependency not met.  

**Supported Rules:**  
- **Prerequisite Dependency:** `preview_ready` requires at least one unmet prerequisite (e.g., a missing component like `layout_ready`, `raster_ready`, or another foundational tool).  
- **Installation Order Sensitivity:** The failure occurred despite installing `glyph`, `font`, and `text` first, suggesting dependencies beyond these components.  

**Untested Possibilities:**  
- A prerequisite component (e.g., `layout`, `raster`, or `runtime` configuration) was not installed or improperly configured.  
- The `preview` component might require a specific sequence of installations not tested here.  

**Evidence-Ruled-Out Cases:**  
- The failure was not due to insufficient work units (10 remaining after prior steps).  
- The failure was not due to redundant installation (no prior `preview_ready` state existed).  

**Alternative Explanations Preserved:**  
- The missing prerequisite could involve an untested component or a rule not triggered by the installed set (`glyph`, `font`, `text`, `runtime`).  
- The `preview` component might depend on a combination of components not yet explored.  

**Applicability:**  
This skill applies to tasks requiring `preview_ready`, emphasizing the need to verify prerequisites beyond `runtime_ready`, `glyph`, `font`, and `text`. Further testing with alternative installation sequences or additional components is required.
</trajectory_skill>

<trajectory_skill id="CU12-R13">


### Provisional Skill: Print Component Installation Sequence

**Supported Rule**:  
To achieve `print_ready`, install the following components in sequence:  
1. `runtime_ready`  
2. `glyph_ready`  
3. `font_ready`  
4. `text_ready`  
5. `raster_ready`  
6. `print_ready`  

**Applicability**:  
- The trajectory confirms that installing these components in this order (with no prior conflicts) successfully produced `print_ready` and allowed submission.  
- Each intermediate installation step added the corresponding output to `available_outputs` without voiding the image, suggesting no prerequisites were missing at the time of installation.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `print_ready` be achieved with fewer components (e.g., skipping `glyph_ready` or `raster_ready`)? The evidence does not rule this out.  
- **Alternative Explanation**: The order of installation may not be strictly required (e.g., `runtime_ready` might be a prerequisite for all components, not just `print_ready`).  

**Observations**:  
- The trajectory’s success depends on installing all listed components before `print_ready`.  
- No irreversible failures occurred during installation, and submission was valid once `print_ready` was achieved.  

**Preserved Alternatives**:  
- Independent installations (e.g., `install_font` before `install_glyph`) may be reordered if dependencies permit.  
- The necessity of components like `text_ready` or `raster_ready` for `print_ready` remains unproven by this case alone.
</trajectory_skill>