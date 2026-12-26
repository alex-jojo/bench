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

<trajectory_skill id="CU12-R02">


### Provisional Skill: Export Dependency Inference

**Observed Rule**:  
Installing `export_ready` requires prerequisite components beyond `runtime_ready`. In this case, attempting `install_export` after `install_glyph` and `install_font` failed with a "missing_processing_prerequisite" error, indicating unresolved dependencies.

**Applicable Context**:  
- Starting stock included `runtime_ready` (sufficient for some installations but not export).  
- Intermediate steps installed `glyph_ready` and `font_ready`, but `export_ready` still failed.  
- The error implies a missing dependency (e.g., `layout_ready`, `pdf_ready`, or another untested component) was not addressed.  

**Untested Possibilities**:  
- Other components (e.g., `layout`, `pdf`, or `raster`) might be prerequisites for `export_ready`.  
- Alternative installation sequences (e.g., installing `layout` first) could resolve the dependency.  

**Evidence-Ruled-Out Cases**:  
- Direct installation of `export_ready` without addressing its prerequisites is invalid in this context.  

**Preserved Alternatives**:  
- The dependency graph for `export_ready` is not fully specified; further testing is needed to confirm required components.  
- Reordering installations (e.g., `install_layout` before `install_export`) may succeed but remains untested here.  

**Action Guidance**:  
Inspect available outputs and dependencies before installing `export_ready`. Prioritize resolving unmet prerequisites (e.g., `layout_ready`) to avoid voiding the image.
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