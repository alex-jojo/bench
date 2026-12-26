<trajectory_skill id="CU12-R01">


### Provisional Skill: Export Installation Sequence

**Supported Rules & Observations**  
- **Installation Order**: In this instance, `install_runtime`, `install_glyph`, `install_font`, `install_layout`, `install_pdf`, and finally `install_export` succeeded in sequence. The terminal submission confirmed `export_ready` as the required output.  
- **Resource Constraints**: Each installation consumed 1 work unit, leaving 5 units at submission. No prior inspections were performed, so dependencies between components (e.g., whether `export` requires `layout` or `pdf`) remain unverified.  
- **Submission Timing**: Submission occurred only after all intermediate components (`runtime_ready`, `glyph_ready`, etc.) were available, suggesting a possible implicit dependency chain, though not explicitly stated in the rules.  

**Unresolved Cases**  
- **Alternative Orders**: The evidence does not rule out shorter paths (e.g., installing only `export` directly if no prerequisites exist). However, this case’s success relied on prior installations, which may or may not be necessary in other scenarios.  
- **Prerequisite Assumptions**: The trajectory assumes dependencies between components (e.g., `layout` or `pdf` enabling `export`), but the rules do not specify such requirements. Independent installations (e.g., `install_export` first) remain untested.  

**Applicability**  
This sequence is valid for this instance but should not be generalized as an "always" rule. Future tasks should verify whether intermediate components are strictly required for `export_ready` or if they were coincidental in this case.
</trajectory_skill>

<trajectory_skill id="CU12-R03">


### Provisional Skill: Font Installation Workflow

**Observed Rule**:  
In this instance, installing the Font component required first installing Runtime and Glyph components. The sequence `install_runtime → install_glyph → install_font` successfully produced `font_ready`, allowing submission. The required output `font_ready` was achieved by installing only the missing components in this order, without voiding the image.

**Applicability**:  
This suggests a possible dependency chain for Font readiness in this case:  
- `runtime_ready` (via `install_runtime`)  
- `glyph_ready` (via `install_glyph`)  
- `font_ready` (via `install_font`)  

However, this is based on a single example and does not confirm universal dependencies. Other sequences or prerequisites (e.g., installing Font directly) remain untested.

**Unresolved Cases**:  
- **Untested Possibility**: Could `font_ready` be achieved without installing `runtime_ready` or `glyph_ready` first? The evidence does not rule this out.  
- **No Confirmed Dependencies**: The instructions state components are "supplier-locked" but do not explicitly define prerequisites. The observed sequence may reflect a contextual constraint rather than a general rule.  

**Preserved Alternatives**:  
- Independent installations (e.g., `install_font` alone) might succeed in other scenarios.  
- Reordering legal installations (e.g., `install_glyph` before `install_runtime`) could be valid if untested.  

**Submission**:  
Once `font_ready` is confirmed via `inspect` or installation, use `submit_installation` to finalize the order.
</trajectory_skill>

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

<trajectory_skill id="CU12-R10">


### Provisional Skill: PDF Installation Prerequisite Dependency

**Observed Rule**:  
Installing `pdf_ready` requires unmet prerequisites beyond `runtime_ready`, `font_ready`, and `glyph_ready`. The attempt to install `install_pdf` failed with `missing_processing_prerequisite`, indicating a dependency not satisfied by the current `available_outputs` (font, glyph, runtime).

**Applicability**:  
- **Established**: The PDF component depends on at least one uninstalled prerequisite (e.g., `layout_ready`, `export_ready`, or another component not yet verified).  
- **Untested Possibility**: The missing prerequisite could be a non-visual component (e.g., `runtime_ready` dependencies not fully initialized).  
- **Evidence-Ruled Out**: The presence of `runtime_ready`, `font_ready`, and `glyph_ready` alone is insufficient for `pdf_ready` installation.  

**Unresolved Cases**:  
- No explicit dependency graph is provided, so alternative prerequisites (e.g., `layout_ready`, `export_ready`) remain hypothetical.  
- The failure does not specify which prerequisite was missing, leaving multiple possibilities.  

**Preserved Inputs/Operations**:  
- Reuse `runtime_ready` (supplied).  
- Independent installations (glyph, font) do not conflict with PDF dependency checks.  

**Goal Scope**:  
Install missing prerequisites (e.g., `layout_ready`) before attempting `install_pdf`. Avoid voiding the image by validating dependencies via `inspect` before installation.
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