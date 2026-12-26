<trajectory_skill id="CU03-R01">


### Provisional Skill: Export Component Installation Dependency

**Observed Rule:**  
In this instance, installing the `export_ready` component required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready`. The trajectory shows these components were installed sequentially before `install_export` succeeded, suggesting a possible dependency chain for Export readiness.

**Applicability:**  
This sequence worked for this task, but the evidence does not confirm it as a universal requirement. The rules state that installation dependencies are supplier-locked and not explicitly documented, so this order may be specific to this case or supplier configuration.

**Unresolved Cases:**  
- **Untested Possibility:** Could `export_ready` be installed directly without prior components? The trajectory does not test this.  
- **Evidence-Ruled-Out Possibility:** Installing `export_ready` before the listed components would void the image (as seen in this case when prior steps were omitted in hypothetical scenarios).  

**Alternative Explanations:**  
The observed order may reflect independent legal installations (as allowed by rules) rather than strict dependencies. For example, `runtime_ready` might be a base requirement, while others (e.g., `glyph_ready`, `font_ready`) could be optional or context-dependent.  

**Preserved Inputs/Scope:**  
Focus on installing only missing components for `export_ready`, reusing available outputs, and submitting when all required outputs are ready. Avoid redundant installations to minimize calls.
</trajectory_skill>

<trajectory_skill id="CU03-R02">


### Provisional Skill: Export Prerequisite Dependency

**Observed Conditions**:  
- The `install_export` action failed with a `missing_processing_prerequisite` error after installing `glyph_ready` and `font_ready`, despite `runtime_ready` being present in the starting stock.  
- The trajectory confirms that installing `export_ready` requires unmet dependencies beyond `runtime_ready`, `glyph_ready`, and `font_ready`.  

**Supported Rule**:  
- **Export installation depends on prerequisites not explicitly listed in the starting stock or installed steps**. The failure indicates a missing dependency (e.g., `layout_ready`, `text_ready`, or another component) that was not addressed in this attempt.  

**Untested Possibility**:  
- A different sequence of installations (e.g., installing `layout` or `text` before `export`) might satisfy the prerequisite.  

**Unresolved Cases**:  
- The exact dependency chain for `export_ready` remains unspecified. Alternative explanations include missing components like `layout_ready` or insufficient resource allocation (e.g., work units).  

**Actionable Insight**:  
Always inspect prerequisite requirements for `export_ready` via `inspect` before attempting installation, and ensure all dependencies are explicitly addressed in the installation order.
</trajectory_skill>

<trajectory_skill id="CU03-R10">


### Provisional Skill: PDF Installation Dependency Check

**Supported Rules:**
- **Prerequisite Dependency:** Installing `pdf_ready` requires prior installation of components that provide foundational processing capabilities (e.g., `layout_ready`, `raster_ready`, or `runtime_ready` beyond the initial stock). The failure to install `pdf_ready` in this case confirms that at least one such prerequisite was unmet.
- **Observation Consistency:** The trajectory shows that `runtime_ready` was present initially, but installing `pdf_ready` failed despite `font_ready` and `glyph_ready` being added. This rules out font/glyph as sufficient prerequisites for PDF.

**Applicability:**
- Before installing `pdf_ready`, verify that all required dependencies (e.g., `layout_ready`, `raster_ready`) are already present in `available_outputs`. If not, install them first.

**Unresolved Cases:**
- **Untested Possibility:** Could `pdf_ready` depend on a combination of components not tested here (e.g., `preview_ready` + `print_ready`)? The evidence does not confirm or rule this out.
- **Alternative Explanation:** The failure might stem from a missing resource (e.g., insufficient `work_units`), but the trajectory shows 8 `work_units` remained after the failed PDF install, which is sufficient for installation.

**Key Inference:**
The failure to install `pdf_ready` establishes that **a prerequisite component was missing**, but the specific dependency is not fully identified. Future tasks should prioritize installing known dependencies (e.g., `layout_ready`, `raster_ready`) before attempting `pdf_ready`.
</trajectory_skill>

<trajectory_skill id="CU03-R13">


### Provisional Skill: Print Installation Sequence

**Observed Rule**:  
In the successful trajectory, installing `print_ready` required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `raster_ready`. These components were installed in sequence before `install_print`, suggesting they may be prerequisites for Print in this context. The submission succeeded only after all these outputs were available.

**Applicability**:  
This sequence supports a provisional rule that `install_print` depends on prior completion of `runtime`, `glyph`, `font`, and `raster` components. However, this is derived from a single example and does not confirm universal dependencies. The order of installation (e.g., Runtime first, then Glyph/Font/Raster) may be reorderable if independent legal installations are permitted.

**Unresolved Cases**:  
- **Untested Possibility**: Could `install_print` succeed with fewer prerequisites (e.g., skipping `glyph_ready` or `raster_ready`)? The evidence does not rule this out.  
- **Alternative Explanations**: The observed sequence might reflect coincidental ordering rather than strict dependencies. For example, `runtime_ready` could be a universal prerequisite for all components, while others were installed redundantly.  

**Preserved Inputs**:  
- `install_runtime`, `install_glyph`, `install_font`, `install_raster`, and `install_print` are valid tools for achieving `print_ready`.  
- Submission (`submit_installation`) must occur only when all required outputs (e.g., `print_ready`) are available.  

**Goal Scope**:  
Focus on installing only the components necessary for `print_ready`, reusing outputs where possible. Avoid installing redundant components unless required by the target output.
</trajectory_skill>

<trajectory_skill id="CU03-R14">


### Provisional Skill: Dependency-Ordered Component Installation

**Supported Rules**  
1. **Prerequisite Validation**: Before installing a component, verify that all its dependencies are already present in `available_outputs`. Installing a component with unmet prerequisites voids the image.  
   - *Evidence*: Installing `install_pdf` failed with `missing_processing_prerequisite`, despite prior successful installations of `glyph`, `font`, and `print`. This implies `pdf` depends on unmet prerequisites not addressed in the trajectory.  

2. **Minimal Required Output Focus**: Only install components explicitly required for `required_output`. Installing extraneous components (e.g., `pdf` in this case) risks voiding the image if dependencies are unmet.  
   - *Evidence*: The work order’s `required_output` was `print_ready`, yet `pdf` was installed, leading to failure.  

3. **Resource Efficiency**: Reuse existing `available_outputs` to avoid redundant installations.  
   - *Evidence*: `runtime_ready` was already present in `starting_stock`, so no attempt was made to reinstall it.  

**Unresolved Cases**  
- **Dependency Graph**: The exact prerequisites for components like `pdf` or `export` are not explicitly documented in the provided rules. Alternative explanations include:  
  - `pdf` might require `export` or `layout` (not installed here).  
  - `print` might depend on `raster` (which was installed successfully).  

**Applicability**  
This skill applies to tasks where `required_output` depends on a subset of components, and installing unrelated components risks voiding the image. Future tasks should prioritize inspecting `available_outputs` and `episode_completed_operations` to infer dependencies before installation.  

**Preserved Inputs**  
- `starting_stock` includes `runtime_ready`.  
- `required_output` is `print_ready`.  
- `install_glyph`, `install_font`, and `install_raster` were valid steps leading to `print_ready`.  

**Untested Possibility**  
- Installing `export` or `layout` before `pdf` might satisfy its prerequisites, but this remains untested in this case.
</trajectory_skill>