---
name: dependency-cu03-cu03-r14
description: |
  Provisional Skill: Dependency-Ordered Component Installation
---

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
