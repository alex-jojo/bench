

# Markdown Skill: Component Installation and Dependency Resolution for CU06  

## Application Procedure  
1. **Inspect Initial State**:  
   - Use `inspect` to determine `available_outputs` (supplied via `starting_stock`) and remaining work units.  
   - Identify the target output (e.g., `export_ready`, `font_ready`, or other components).  

2. **Verify Dependencies**:  
   - For the target component, confirm all prerequisites are present in `available_outputs`.  
   - For example:  
     - `export_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready` (in sequence).  
     - `font_ready` requires `runtime_ready` and `glyph_ready`.  
     - `preview_ready` requires unobserved prerequisites (e.g., `layout_ready` or `export_ready`).  

3. **Install Components Sequentially**:  
   - Install prerequisite components in the observed order (e.g., `runtime`, `glyph`, `font`, `text`, `layout`, `pdf` for `export_ready`).  
   - Reuse existing outputs (e.g., `runtime_ready` from `starting_stock`).  
   - Avoid installing non-essential components (e.g., `print_ready` unless required for dependencies).  

4. **Check for Failures**:  
   - If an installation fails due to missing prerequisites (e.g., `install_export` fails), stop and re-evaluate dependencies.  
   - Reinspect `available_outputs` to identify missing components.  

5. **Submit When Ready**:  
   - Submit only when **all required outputs** (including the target component) are explicitly listed in `available_outputs`.  
   - Ensure no redundant installations (e.g., installing a component already present voids the image).  

---

## Conditional Rules  
- **Dependency Chains**:  
  - `export_ready` → `runtime`, `glyph`, `font`, `text`, `layout`, `pdf` (in sequence).  
  - `font_ready` → `runtime`, `glyph`.  
  - `preview_ready` → unobserved prerequisites (e.g., `layout`, `export`, or others).  
  - `pdf_ready` → `layout`, `text` (or other components).  

- **Single-Use Constraint**:  
  - Installing a component already present in `available_outputs` voids the image and ends the order.  
  - Missing prerequisites (e.g., `layout_ready` for `preview_ready`) trigger irreversible failures.  

- **Submission Validity**:  
  - Submit only when all requested outputs (e.g., `export_ready`, `font_ready`) are in `available_outputs`.  
  - Submission ends the order.  

- **Resource Management**:  
  - Each installation consumes 1 work unit. Monitor remaining units to avoid premature exhaustion.  
  - Use `inspect` to track progress and available resources.  

- **Reordering Flexibility**:  
  - Independent components (e.g., `install_glyph`, `install_font`) may be reordered if they do not affect dependencies.  
  - However, critical dependencies (e.g., `layout` for `pdf_ready`) must be installed in sequence.  

---

## Unresolved Cases  
1. **Exact Dependency Relationships**:  
   - The precise prerequisites for components like `preview_ready`, `print_ready`, or `raster_ready` remain unconfirmed.  
   - For example, `preview_ready` may depend on `layout_ready` or `export_ready`, but this is untested.  

2. **Alternative Installation Orders**:  
   - Some components (e.g., `glyph_ready`) may succeed without `runtime_ready` as a prerequisite, but this is not definitively proven.  
   - The observed success of `glyph_ready` without `runtime_ready` does not rule out hidden dependencies.  

3. **Unlisted Prerequisites**:  
   - Components like `preview_ready` or `print_ready` may require unstated dependencies (e.g., `raster_ready`, `pdf_ready`).  

4. **Generalization Limitations**:  
   - This skill is derived from a single instance (CU06) and may not apply universally.  
   - Dependency chains (e.g., `font_ready` → `layout_ready` → `export_ready`) are inferred but not explicitly defined in the rules.  

---

## Notes  
- **Failed Submissions**: A failed `install_export` or `install_preview` is evidence against that outcome for the observed case only.  
- **Prerequisite Checks**: Always use `inspect` before installing a component to verify `available_outputs`.  
- **Avoid Redundant Steps**: Do not install components unnecessary for the target output (e.g., `print_ready` if `export_ready` is the goal).  

This skill balances observed dependency patterns with unresolved uncertainties, ensuring safe installation while acknowledging limitations in generalization.