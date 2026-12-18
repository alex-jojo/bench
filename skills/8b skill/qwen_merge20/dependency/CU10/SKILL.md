

# Skill: Component Installation Workflow for Target Output  

## Application Procedure  
1. **Inspect Available Outputs**: Use `inspect` to confirm `available_outputs` and `remaining_resources`.  
2. **Install Missing Components**: Install components in an order that satisfies prerequisites for the target output (e.g., `export_ready`, `font_ready`, etc.).  
3. **Verify Dependencies**: Ensure all prerequisites for the target output are installed before attempting its installation.  
4. **Submit When Ready**: Call `submit_installation` only when the required output is in `available_outputs` and no prerequisites are missing.  

---

## Conditional Rules  
- **Rule 1: Prerequisite Installation**  
  If the target output (e.g., `export_ready`, `font_ready`, `text_ready`) requires specific components (e.g., `runtime_ready`, `font_ready`, `glyph_ready`), install those components first.  
  - **Example**: `text_ready` requires `font_ready`, `glyph_ready`, and `runtime_ready` to be installed.  
  - **Exception**: If a component is already in `available_outputs` (e.g., from `starting_stock`), skip it.  

- **Rule 2: Work Unit Management**  
  If installing a component consumes 1 work unit, ensure `remaining_resources` are sufficient for the installation sequence.  
  - **Example**: Installing 7 components (e.g., `runtime`, `glyph`, `font`, `text`, `raster`, `pdf`, `export`) consumes 7 work units.  

- **Rule 3: Dependency Chain Validation**  
  If installing a component fails with `missing_processing_prerequisite`, infer that a prerequisite is missing and install it before retrying.  
  - **Example**: `install_export` failed due to missing `layout_ready` or `text_ready`.  

- **Rule 4: Submission Condition**  
  If the required output (e.g., `export_ready`, `font_ready`) is in `available_outputs` and no prerequisites are missing, call `submit_installation`.  
  - **Exception**: Submit only after all requested outputs are explicitly achieved.  

- **Rule 5: Independent Installations**  
  If components are not prerequisites for the target output (e.g., `preview_ready` for `export_ready`), they may be installed in any order.  
  - **Example**: `install_glyph` and `install_font` can be reordered if they are not required for `export_ready`.  

- **Rule 6: Single-Use Constraint**  
  If a component is already in `available_outputs`, installing it again voids the image. Avoid redundant installations.  

---

## Unresolved Cases  
1. **Export Prerequisites**:  
   - The exact prerequisites for `export_ready` (e.g., `layout_ready`, `text_ready`, or others) are not explicitly defined.  
   - The failure of `install_export` in some trajectories rules out `runtime_ready` or `font_ready` as sole prerequisites.  

2. **Alternative Installation Orders**:  
   - While the observed sequence (e.g., `runtime → glyph → font → text → raster → pdf → export`) works, other orders (e.g., `preview` before `export`) may also be valid if dependencies are met.  
   - The trajectory’s order may reflect a default or arbitrary choice, not a strict dependency.  

3. **Preview and Print Dependencies**:  
   - `preview_ready` may require `layout_ready` or `raster_ready`, but this is unconfirmed.  
   - `print_ready` failed due to a missing prerequisite, likely `preview_ready`, but other components (e.g., `text_ready`) could also be required.  

4. **Component Redundancy**:  
   - Some components (e.g., `font_ready`, `raster_ready`) may not be strictly required for the target output but were installed as part of a broader process.  
   - Future tasks may require omitting non-essential components.  

5. **Unlisted Dependencies**:  
   - Prerequisites for components like `preview_ready` or `screen_ready` may involve components not explicitly listed in the tools (e.g., `layout_ready`, `text_ready`).  

---

## Caveats  
- A single successful trajectory does not confirm all valid installation sequences.  
- The skill assumes that components listed in the trajectory are required, but the rules state to install only missing components.  
- Conflicts between rules (e.g., dependency order vs. reordering) are resolved by checking conditions, but some ambiguities remain unresolved.  

---  
This skill is provisional and should be validated against tasks with explicit dependency rules or alternative component sets.