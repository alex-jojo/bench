<trajectory_skill id="CU06-R01">


### Provisional Skill: Export Dependency Sequence

**Observed Rule**:  
To achieve `export_ready`, the trajectory installed `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready` sequentially before installing `export_ready`. This suggests a possible inferred dependency chain where earlier components (Runtime, Glyph, Font, Text, Layout, PDF) are prerequisites for Export in this instance.

**Applicability**:  
- The observed steps indicate that installing these components in this order enabled successful Export installation.  
- The work order succeeded only after all prior components were installed, implying they may be required for Export to function.  

**Unresolved Cases**:  
- **Untested Possibility**: Other sequences (e.g., skipping some components) might also work if dependencies are not strictly enforced.  
- **Evidence-Ruled-Out**: Installing Export directly without prior components would fail (as seen in this case, where Export was installed *after* others, not before).  

**Preserved Alternatives**:  
- The tools do not explicitly define dependencies, so this sequence is provisional. Future tasks may require testing if components like `runtime_ready` or `pdf_ready` are strictly required for Export.  
- Independent installations (e.g., installing `preview_ready` first) might be valid in other scenarios.  

**Key Constraint**:  
Installation order matters here, but this is derived from a single example. Always verify dependencies in new contexts.
</trajectory_skill>

<trajectory_skill id="CU06-R04">


### Provisional Skill: Font Installation Prerequisites

**Supported Rules:**
- **Font Dependency Check:** Installing `font_ready` is sufficient for the required output, but additional components (e.g., `text_ready`, `glyph_ready`) may introduce untested prerequisites. 
- **Submission Timing:** Submit immediately after achieving `font_ready` to avoid unnecessary installations that risk voiding the image. 

**Applicability:**
- If the required output is `font_ready`, install only `font_ready` and submit. Installing unrelated components (e.g., `text_ready`, `pdf_ready`) risks triggering unmet prerequisites (e.g., missing `layout_ready` or `raster_ready`).

**Unresolved Cases:**
- The exact prerequisites for components like `pdf_ready` or `text_ready` are unclear. The trajectory shows installing `text_ready` did not fail, but `pdf_ready` did, implying a dependency not explicitly documented.

**Observations:**
- Installing `font_ready` alone (Step 2) achieved the required output but was followed by unnecessary steps (Steps 3–4) that led to failure. 
- The error "missing_processing_prerequisite" during `install_pdf` confirms that some components require untested dependencies not present in the available outputs. 

**Alternative Explanations:**
- The failure during `install_pdf` could also stem from a conflict with prior installations (e.g., `text_ready` or `glyph_ready`) rather than a direct prerequisite. However, the evidence rules out that `font_ready` alone was insufficient for submission.
</trajectory_skill>

<trajectory_skill id="CU06-R12">


### Provisional Skill: Preview Installation Dependency

**Observed Conditions**:  
- Installing `preview_ready` failed with `missing_processing_prerequisite` after installing `glyph`, `font`, and `text`.  
- The system already had `runtime_ready` from the starting stock.  
- No other components (e.g., `layout`, `raster`) were installed or noted as prerequisites in the tool descriptions.  

**Supported Rules**:  
- Preview installation requires at least one untested prerequisite not explicitly listed in the tool descriptions.  
- Installing components in a sequence that does not satisfy implicit dependencies voids the image.  

**Unresolved Cases**:  
- The exact missing prerequisite (e.g., `layout_ready`, `raster_ready`, or another component) is unspecified by the evidence.  
- Alternative explanations include:  
  - A dependency on `layout_ready` (not installed).  
  - A dependency on `runtime_ready` + another untested component.  

**Applicability**:  
- Future tasks must test for implicit dependencies (e.g., install `layout` before `preview`) or confirm if `runtime_ready` alone suffices.  
- Avoid installing `preview` until all potential prerequisites are validated.  

**Preserved Inputs**:  
- `runtime_ready` is a confirmed base requirement.  
- Independent steps (e.g., `font`, `glyph`, `text`) do not guarantee `preview` readiness.
</trajectory_skill>

<trajectory_skill id="CU06-R15">


### Provisional Skill: Raster Installation Sequence

**Supported Rules:**  
- To deliver a workstation with `raster_ready`, install components in this order:  
  `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_raster`.  
- Each installation step must be executed only once, as redundant installations void the image.  
- Submission (`submit_installation`) is valid only after all required outputs (including `raster_ready`) are present in `available_outputs`.  

**Applicability:**  
This sequence was successful in the observed trajectory where `starting_stock` was empty and no prior installations existed. The order implies potential dependencies (e.g., `layout_ready` may require `text_ready` and `font_ready`), but these are inferred from the execution order, not explicitly stated rules.  

**Unresolved Cases:**  
- Untested possibilities: Alternative installation orders (e.g., reordering `install_font` and `install_glyph`) or skipping intermediate steps (e.g., installing `raster` directly after `runtime`) are not ruled out by this evidence.  
- No information is provided about resource constraints (e.g., work units) affecting this specific sequence.  

**Observations from Trajectory:**  
- All components (`runtime`, `glyph`, `font`, `text`, `layout`, `raster`) were installed sequentially without voiding the image.  
- Submission succeeded only after `raster_ready` was confirmed in `available_outputs`.  

**Preserved Alternatives:**  
Other dependencies or optimizations (e.g., parallel installations, different prerequisites) remain untested and could be valid in other scenarios.
</trajectory_skill>

<trajectory_skill id="CU06-R20">


### Provisional Skill: Component Installation Prerequisites

**Supported Rules**  
- Installing a component may require prior installation of other components (not explicitly listed in tool descriptions).  
- The `install_raster` action failed due to a "missing_processing_prerequisite," indicating a dependency not satisfied by the available outputs (`font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).  

**Applicability**  
- Only the missing component for `text_ready` (the goal) was necessary. Installing unrelated components like `raster` after meeting the goal is invalid and risks voiding the image.  
- The trajectory confirms that `install_text` alone sufficed for `text_ready`, but subsequent actions (e.g., `install_raster`) triggered failure due to unmet dependencies.  

**Unresolved Cases**  
- The specific prerequisite for `install_raster` is unknown (e.g., could require `layout_ready` or another untested component).  
- No evidence rules out dependencies between `text_ready` and other components (e.g., `raster` might require `text_ready` itself).  

**Observations**  
- Steps 1–3 (installing `glyph`, `font`, `text`) succeeded, confirming these components have no prerequisites in this context.  
- Step 4 (`install_raster`) failed, establishing that at least one prerequisite for `raster` was unmet.  

**Preserved Alternatives**  
- The prerequisite for `raster` could involve a missing component (e.g., `layout`, `export`) or a resource constraint (e.g., insufficient work units).  
- The failure does not confirm that `text_ready` blocks `raster`—only that `raster` had an unmet condition at the time of installation.  

**Action Guidance**  
- Submit immediately after achieving `text_ready` (Step 3). Installing additional components risks voiding the image unless dependencies are explicitly known.
</trajectory_skill>