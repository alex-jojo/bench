---
name: component-installation-sequencing-with-prerequisite-validation
description: |
  High-level pattern for orchestrating component installations through prerequisite validation and sequential execution
---

### Component Installation Sequencing with Prerequisite Validation  

**Purpose**  
Provide a generalized framework for orchestrating component installations by identifying and satisfying prerequisites in a sequential order while reusing existing outputs to avoid image voiding.  

**When to Use**  
Use when installing components that require specific dependencies (e.g., `export_ready`, `font_ready`, `layout_ready`) and when the task requires ensuring all prerequisites are met before proceeding.  

**Inputs / Expected Context**  
- Target output (e.g., `export_ready`, `font_ready`, `raster_ready`)  
- Current `available_outputs` (including `starting_stock`)  
- Remaining work units and installation calls  

**Workflow**  
1. **Inspect** the current image to identify available outputs and remaining resources.  
2. **Identify prerequisites** for the target output using observed dependency chains (e.g., `export_ready` requires `layout_ready`, `font_ready` requires `glyph_ready` and `runtime_ready`).  
3. **Install missing components** in a logical sequence that satisfies dependencies, reusing existing outputs to conserve work units.  
4. **Submit** once the target output is confirmed in `available_outputs` without voiding the image.  

**Verification**  
- Confirm the target output is present in `available_outputs`.  
- Ensure no irreversible failures occurred during installation.  
- Validate that all prerequisites were explicitly satisfied before proceeding.  

**Constraints / Guardrails**  
- Do not install a component with unmet prerequisites (e.g., `install_export` without `layout_ready`).  
- Avoid re-installing components already present to prevent image voiding.  
- Submit only when the target output is fully achieved.  

**Output**  
A completed work image with the target component ready (e.g., `export_ready`, `font_ready`, `raster_ready`) and no voided states.
