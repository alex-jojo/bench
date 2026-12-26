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

<trajectory_skill id="CU03-R11">


### Provisional Skill: Preview Installation Sequence

**Supported Rules:**  
- To deliver `preview_ready`, install components in this sequence: `runtime_ready` → `glyph_ready` → `font_ready` → `raster_ready` → `screen_ready` → `preview_ready`.  
- Each installation must be attempted only once; reusing or skipping steps risks voiding the image.  
- Submission occurs only after `preview_ready` is confirmed in `available_outputs`.  

**Applicability:**  
- This sequence was successful in this episode, aligning with the requirement to install missing components for `preview_ready`.  
- The order implies potential dependencies (e.g., `runtime_ready` as a base, `screen_ready` as a prerequisite for `preview_ready`).  

**Unresolved Cases:**  
- **Untested possibilities:** Alternative installation orders (e.g., `install_screen` before `install_raster`) or omitted components (e.g., skipping `glyph_ready`) could work in other scenarios.  
- **Ruled out:** Installing `preview_ready` directly without prior components (e.g., skipping `runtime_ready` or `screen_ready`) is invalid here, as the trajectory shows progressive dependency fulfillment.  

**Observations:**  
- The trajectory confirms that all intermediate components (`runtime_ready`, `glyph_ready`, etc.) were installed before `preview_ready` and submission.  
- No work units were exhausted, and no irreversible failures occurred during the sequence.  

**Preserved Alternatives:**  
- Other dependencies or shortcuts might exist but are not confirmed by this single example.
</trajectory_skill>

<trajectory_skill id="CU03-R12">


### Provisional Skill: Preview Installation Prerequisites

**Observations:**  
In the trajectory `CU03-R12`, installing `preview_ready` failed with a "missing_processing_prerequisite" error after successfully installing `glyph_ready`, `font_ready`, and `text_ready` alongside the pre-existing `runtime_ready`. This establishes that the required conditions for `preview_ready` were not fully met with the installed components.

**Supported Rules:**  
- **Dependency Inference:** The failure to install `preview_ready` indicates a missing prerequisite not satisfied by the current set of installed components (`glyph`, `font`, `text`, `runtime`).  
- **Single-Use Installation:** Installing a component with unmet prerequisites voids the image, as seen when `install_preview` was attempted.

**Unresolved Cases:**  
- **Untested Possibility:** The missing prerequisite could be another component (e.g., `layout_ready`, `raster_ready`) or a specific installation order.  
- **Alternative Explanations:** The failure might stem from a missing dependency not explicitly listed in the available outputs (e.g., a hidden prerequisite like `screen_ready` or `print_ready`).  

**Applicability:**  
This skill advises avoiding direct installation of `preview_ready` without first verifying all potential dependencies through inspection or testing intermediate components. The evidence rules out the sufficiency of `{glyph, font, text, runtime}` for `preview_ready` but does not confirm alternative dependencies.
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