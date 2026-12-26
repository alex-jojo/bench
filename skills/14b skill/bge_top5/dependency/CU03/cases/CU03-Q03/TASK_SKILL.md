<trajectory_skill id="CU03-R08">


### Provisional Skill: Layout Installation Prerequisites

**Observed Rule**:  
To achieve `layout_ready`, installing `glyph`, `font`, and `text` in sequence before `layout` is effective. The initial `runtime_ready` in starting_stock is required but not explicitly actionable.

**Applicability**:  
- **Supported**: The trajectory confirms that `layout_ready` can be delivered by installing `glyph` → `font` → `text` → `layout` (steps 1–4).  
- **Unresolved**: Dependencies for components beyond `layout` (e.g., `preview`) are not fully tested here. The failure at step 6 (`install_preview`) indicates a missing prerequisite, but the exact dependency is unspecified.  

**Critical Constraints**:  
- Installing components not directly required for `layout_ready` (e.g., `raster`, `preview`) risks voiding the image due to unmet prerequisites.  
- The task success was halted by an untested dependency for `preview`, which the evidence does not rule out but confirms as invalid in this context.  

**Alternative Explanations**:  
- The `preview` failure might stem from missing dependencies unrelated to `layout` (e.g., `export_ready` or `print_ready`).  
- The order of installations (e.g., `raster` before `layout`) may not affect `layout_ready` but could trigger hidden validation rules.  

**Preserved Inputs**:  
- `runtime_ready` is a mandatory base state.  
- Only components explicitly needed for `layout_ready` should be installed to avoid unnecessary work-unit expenditure.
</trajectory_skill>

<trajectory_skill id="CU03-R09">


### Provisional Skill: PDF Installation Dependency Chain  
**Observed Rule**: To achieve `pdf_ready`, install `runtime_ready` first, followed by `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and finally `pdf_ready`. This sequence successfully produced `pdf_ready` in the given trajectory.  

**Applicability**:  
- The trajectory confirms that installing `pdf_ready` required prior installation of `runtime`, `glyph`, `font`, `text`, and `layout`.  
- No prior failures or voids occurred during this sequence, suggesting these components may be prerequisites for `pdf_ready`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `pdf_ready` be installed with a subset of these prerequisites (e.g., skipping `glyph` or `text`)? The evidence does not rule this out.  
- **Alternative Order**: The trajectory’s success does not confirm that this is the *only* valid order—other sequences might work if dependencies are met.  

**Preserved Explanations**:  
- The observed steps do not prove that `runtime`, `glyph`, `font`, `text`, and `layout` are *necessarily* required for `pdf_ready` in all cases.  
- The single example rules out invalid actions (e.g., installing `pdf` without `runtime`), but does not establish universal dependencies.  

**Key Constraint**:  
- Installing a component with missing prerequisites (e.g., `pdf` without `layout`) would void the image, but this was not tested here.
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