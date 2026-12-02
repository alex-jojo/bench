

```markdown
# Skill: Component Installation and Submission for CU07

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify `starting_stock` and available_outputs. Confirm `runtime_ready` is present (always supplied).
2. **Install Components in Sequence**: Follow the observed dependency chain:  
   `runtime_ready → glyph_ready → font_ready → text_ready → layout_ready → raster_ready → pdf_ready → export_ready`  
   Install missing components in this order, reusing supplied outputs (e.g., `runtime_ready`).
3. **Validate Prerequisites**: Before installing any component, ensure all required outputs are in `available_outputs`. Use `inspect` to verify.
4. **Manage Work Units**: Prioritize installations with minimal work unit cost (e.g., install `glyph_ready`/`font_ready` early to preserve units for later steps).
5. **Submit When Ready**: Only submit after all required outputs (e.g., `export_ready`) are explicitly in `available_outputs`. Avoid submitting prematurely.

## Conditional Rules
- **Dependency Order**:  
  - Install `glyph_ready` before `font_ready`, `text_ready`, and `layout_ready`.  
  - Install `font_ready` before `text_ready` and `layout_ready`.  
  - Install `layout_ready` before `raster_ready`, `pdf_ready`, and `export_ready`.  
  - `pdf_ready` and `export_ready` require all prior components in the chain.  
- **Prerequisite Enforcement**:  
  - Installing a component with missing prerequisites (e.g., `export_ready` without `pdf_ready`) voids the image.  
  - Reuse `runtime_ready` from `starting_stock` to avoid redundant installations.  
- **Submission Validity**:  
  - Submit only when all required outputs (e.g., `export_ready`) are in `available_outputs`.  
  - Submitting with incomplete dependencies (e.g., missing `layout_ready`) fails.  
- **Work Unit Limits**:  
  - Each installation consumes one work unit. Start with 11 units, preserving at least 3 for critical steps (e.g., `export_ready`).  

## Unresolved Cases
- **Dependency Ambiguity**:  
  - The exact prerequisites for `export_ready` (e.g., `pdf_ready` or `raster_ready`) are unconfirmed.  
  - `preview_ready` and `print_ready` may require unlisted components (e.g., `layout_ready` or `screen_ready`).  
- **Alternative Orders**:  
  - Independent installations (e.g., `font_ready` before `glyph_ready`) may work but are untested.  
  - `pdf_ready` could be installed earlier if dependencies are implicit.  
- **Redundant Installations**:  
  - Installing non-essential components (e.g., `screen_ready` or `preview_ready`) risks voiding the image.  
  - `font_ready` alone might suffice for some tasks (e.g., R03), but this is unverified.  
- **Resource Constraints**:  
  - Work unit exhaustion (e.g., installing 7 components with 11 units) may affect success.  
  - `preview_ready` failures could stem from resource limits rather than missing prerequisites.  

## Notes
- This skill is derived from observed success in CU07 but does not guarantee universal applicability.  
- Conflicts between rules (e.g., installing `pdf_ready` before `layout_ready`) are unresolved.  
- Submit only when all required outputs are explicitly present to avoid invalidation.  
```