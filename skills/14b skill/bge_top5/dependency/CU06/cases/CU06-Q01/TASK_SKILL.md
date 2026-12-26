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

<trajectory_skill id="CU06-R02">


### Provisional Skill: Export Dependency Resolution

**Observed Rules**:  
- Installing `export_ready` requires prerequisites beyond `font_ready`, `glyph_ready`, and `runtime_ready` (already present). The attempt to install `export_ready` after installing `font` and `glyph` failed due to a "missing_processing_prerequisite," ruling out those three as sufficient.  
- The trajectory confirms that installing components in isolation (e.g., `font`, `glyph`) does not satisfy `export`'s dependencies.  

**Untested Possibilities**:  
- Other components (e.g., `layout`, `raster`, or `print`) may be required for `export_ready`.  
- A specific installation order (e.g., `runtime` → `font` → `layout` → `export`) might resolve dependencies.  

**Alternative Explanations**:  
- The failure could stem from a missing component not yet tested (e.g., `layout_ready` or `raster_ready`).  
- The `export` installation might require a combination of components not yet installed.  

**Preserved Scope**:  
- Focus on identifying dependencies for `export_ready` by testing additional components or reordering installations.  
- Avoid reusing failed steps (e.g., reinstalling `export` without addressing prerequisites).  

**Key Constraint**:  
A single failure does not rule out other dependencies; further testing is required to isolate the missing prerequisite.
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

<trajectory_skill id="CU06-R06">


### Provisional Skill: Glyph Installation Prerequisites and Submission Timing

**Supported Rules:**  
1. **Glyph Installation Independence**: Installing `install_glyph` alone suffices to achieve `glyph_ready` when `runtime_ready` is already present (as in starting_stock). No other components are required for this specific target.  
2. **Submission Timing**: Once `glyph_ready` is confirmed via `inspect` or installation, immediate submission via `submit_installation` avoids unnecessary actions that may trigger untested dependencies.  

**Applicability:**  
- This applies when the required_output is strictly `glyph_ready` and no additional components are mandated.  
- The trajectory shows that installing extra components (e.g., `font`, `screen`, `text`) beyond the required output did not improve success but introduced risk.  

**Unresolved Cases:**  
- The failure during `install_print` (step 5) was due to a "missing_processing_prerequisite," but the specific missing component is not identified in the observations. This could be a dependency not listed in the tool descriptions or an interaction between installed components.  
- The evidence rules out that `glyph_ready` requires additional components beyond `runtime_ready`, as it was achieved in step 1.  

**Alternative Explanations Preserved:**  
- The `missing_processing_prerequisite` for `install_print` might involve a component not explicitly named in the available_outputs (e.g., a hidden dependency).  
- The work order’s "required_output" might have implicitly required other components, though this contradicts the explicit instruction to install "only the missing components needed for required_output."  

**Observations from Trajectory:**  
- Step 1: `install_glyph` successfully produced `glyph_ready` with no voiding.  
- Steps 2–4: Installing non-required components (`font`, `screen`, `text`) did not void the image but consumed work units and calls.  
- Step 5: `install_print` triggered irreversible failure, indicating a prerequisite not met (e.g., missing `layout_ready`, `export_ready`, or another unlisted dependency).  

**Actionable Insight:**  
Prioritize submission immediately after achieving `glyph_ready` to avoid untested dependencies from unrelated installations.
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