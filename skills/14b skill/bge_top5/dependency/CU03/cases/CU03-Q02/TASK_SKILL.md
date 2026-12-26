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

<trajectory_skill id="CU03-R07">


### Provisional Skill: Layout Installation Sequence

**Observed Rule:**  
To achieve `layout_ready`, install components in the sequence: **Runtime → Glyph → Font → Text → Layout**, followed by submission. This sequence was successful in the provided trajectory, with each installation contributing to the final output.

**Applicability:**  
- The trajectory confirms that installing `layout_ready` required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`.  
- Each step reduced work units and added the corresponding output to `available_outputs`, indicating no conflicts or missing prerequisites during installation.  
- Submission succeeded only after all required components were installed, aligning with the instruction to "submit when every requested output is ready."

**Unresolved Cases:**  
- **Untested Possibility:** Could `layout_ready` be achieved with fewer components (e.g., skipping `glyph_ready` or `font_ready`)? The evidence does not rule this out, as dependencies are not explicitly defined in the tool descriptions.  
- **Alternative Explanations:** The order of installations (e.g., `font_ready` before `glyph_ready`) might be reorderable if dependencies are not strictly sequential. The trajectory’s success does not confirm an "always" rule.  

**Preserved Inputs/Operations:**  
- Reuse of `available_outputs` (e.g., `runtime_ready` after step 1).  
- Independent installations (e.g., `install_glyph` after `install_runtime`) were legal and did not void the image.  

**Goal Scope:**  
Focus on installing only the components necessary for `layout_ready`, avoiding redundant steps. The trajectory’s path is one valid approach, but other sequences may exist.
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

<trajectory_skill id="CU03-R17">


### Provisional Skill: Screen Installation Sequence

**Supported Rules:**
- To achieve `screen_ready`, install components in a sequence that satisfies dependencies. The observed path: `install_runtime` → `install_glyph` → `install_font` → `install_raster` → `install_screen` succeeded, suggesting potential prerequisites (e.g., `runtime_ready` may be foundational, `raster_ready` may precede `screen_ready`).
- Submit only when all required outputs (e.g., `screen_ready`) are confirmed in `available_outputs`.

**Applicability:**
- This sequence worked for this task, but dependencies are not explicitly documented. Other valid orders (e.g., reordering `font`/`glyph` installations) may exist unless ruled out by the system's internal logic.

**Unresolved Cases:**
- No evidence confirms whether components like `font` or `glyph` are strictly required for `screen_ready` (they may be optional in other contexts).
- The system’s dependency graph is not fully visible; this trajectory does not test alternative sequences or missing components.

**Observations:**
- Each installation step added one new output without voiding the image, implying no conflicts in this case.
- Submission occurred only after `screen_ready` was explicitly listed in `available_outputs`. 

**Preserved Alternatives:**
- The order of non-critical components (e.g., `font` vs. `raster`) may be flexible.
- Other paths (e.g., installing `print` or `pdf` first) could be valid if they do not interfere with `screen_ready` dependencies.
</trajectory_skill>