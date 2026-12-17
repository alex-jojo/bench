

# CU04 Skill: Sequential Component Installation with Dependency Validation

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify available outputs (`available_outputs`) and starting_stock. Confirm which components are pre-installed (e.g., `runtime_ready`).
2. **Install Required Components**: Follow the dependency chain to install components in the order:  
   `runtime_ready → glyph_ready → font_ready → text_ready → layout_ready → pdf_ready → export_ready`.  
   Install each component only if its prerequisite is already available (e.g., `layout_ready` is required for `export_ready`).
3. **Verify Dependencies**: Before installing a component, ensure all prerequisites are met. For example:  
   - `font_ready` requires `runtime_ready` and `glyph_ready`.  
   - `export_ready` requires `layout_ready`.  
   - `pdf_ready` requires `layout_ready` (confirmed by failure in R08).  
4. **Submit Installation**: Once all required outputs (`export_ready`) are installed, use `submit_installation` to finalize the task.

## Conditional Rules
- **Prerequisite Enforcement**:  
  - Install `runtime` first (always required).  
  - Install `glyph` before `font` (confirmed by R03 and R05).  
  - Install `layout` after `text` (R07).  
  - Install `export` last (R01, R02, R08).  
- **Single-Use Constraint**:  
  - Do not reinstall components already in `available_outputs`.  
  - Avoid installing components not explicitly required (e.g., `raster`, `preview`, `print`) unless dependencies are confirmed.  
- **Work Unit Management**:  
  - Use `inspect` to track remaining work units (initial 11).  
  - Prioritize critical dependencies to avoid voiding the image.  
- **Submission Condition**:  
  - Submit only when `export_ready` is explicitly produced and all prerequisites are met.  

## Unresolved Cases
1. **Dependency Ambiguity**:  
   - `pdf_ready` may require additional components (e.g., `raster_ready`) beyond `layout_ready` (R04, R10).  
   - `print_ready` may require `raster_ready` (R14), but this is unconfirmed.  
2. **Redundancy Risk**:  
   - Components like `font`, `text`, or `layout` may be optional for `export_ready`, but the example includes them (R01, R02).  
3. **Hidden Dependencies**:  
   - `export_ready` may depend on unlisted prerequisites (R08).  
   - `preview_ready` may require components like `text_ready` or `layout_ready` (R11, R12).  
4. **Order Flexibility**:  
   - Independent installations (e.g., `screen`, `preview`) may be reordered if dependencies are met, but the observed sequence prioritizes foundational components (R01, R07).  

## Evidence Rules Out
- Installing `export` without `layout_ready` voids the image (R02, R08).  
- Submitting before `export_ready` fails (R01).  
- Reinstalling components already in `available_outputs` ends the task (R11).  

## Key Takeaways
- **Dependency Chain**: Follow the sequence `runtime → glyph → font → text → layout → pdf → export` to ensure all prerequisites are met.  
- **Avoid Redundancy**: Skip non-essential components (e.g., `raster`, `preview`) unless dependencies are confirmed.  
- **Inspect Before Installing**: Use `inspect` to validate prerequisites and track work units.  
- **Submit Only Once**: Finalize the task only after `export_ready` is installed and all dependencies are satisfied.  

This skill balances explicit dependency rules with unresolved ambiguities, ensuring the agent avoids irreversible failures while adhering to the observed trajectory.