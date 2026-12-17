

# Markdown Skill: Sequential Component Installation for Export Readiness  

## **Application Procedure**  
1. **Inspect Initial State**: Use `inspect` to confirm `available_outputs` and starting_stock.  
2. **Verify Required Output**: Check if `export_ready` is already present. If not, proceed to install prerequisites.  
3. **Install Prerequisites in Order**: Follow the sequence `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `pdf_ready` → `export_ready` to ensure dependencies are met.  
4. **Check for Missing Prerequisites**: Before installing a component, use `inspect` to confirm all prerequisites (e.g., `runtime_ready` for `glyph_ready`, `font_ready` for `text_ready`) are available.  
5. **Submit When Ready**: Once `export_ready` is in `available_outputs`, call `submit_installation`.  

## **Conditional Rules**  
- **Dependency Chain**:  
  - `glyph_ready` requires `runtime_ready` (confirmed by CU12-R05).  
  - `font_ready` requires `glyph_ready` and `text_ready` (confirmed by CU12-R04).  
  - `layout_ready` depends on `text_ready`, `glyph_ready`, and `runtime_ready` (CU12-R08).  
  - `pdf_ready` requires `layout_ready` and other untested components (CU12-R10).  
  - `export_ready` depends on `pdf_ready` (CU12-R01).  
- **Independent Installations**:  
  - `font_ready` can be installed directly if not required by other components (CU12-R03).  
  - `text_ready` requires `font_ready` and `glyph_ready` (CU12-R20).  
- **Single-Use Constraint**:  
  - Installing a component with missing prerequisites voids the image (CU12-R02).  
  - Reinstalling a component after it is ready also voids the image.  
- **Work Unit Management**:  
  - Each installation consumes one work unit. Avoid unnecessary steps to conserve resources.  

## **Distinct Supported Cases**  
- **Direct Font Installation**:  
  - If `font_ready` is not required by other components, install it directly (CU12-R03).  
- **Preview Dependency**:  
  - `print_ready` requires `preview_ready` (CU12-R14).  
  - `preview_ready` depends on `text_ready`, `layout_ready`, or other untested components (CU12-R12).  
- **PDF Prerequisites**:  
  - `pdf_ready` may require `layout_ready`, `text_ready`, or other components (CU12-R10).  
  - Direct installation of `pdf_ready` without prerequisites fails (CU12-R10).  
- **Runtime Dependency**:  
  - `glyph_ready` and `text_ready` require `runtime_ready` (CU12-R05, CU12-R20).  

## **Unresolved Cases**  
- **Alternative Dependency Chains**:  
  - The sequence `font_ready` → `glyph_ready` → `text_ready` might work for `text_ready` (CU12-R19), but this is untested.  
  - `preview_ready` may require `export_ready` or `print_ready` (CU12-R12).  
- **Missing Prerequisites**:  
  - The exact prerequisites for `pdf_ready` and `preview_ready` remain undetermined (CU12-R10, CU12-R12).  
- **Order Flexibility**:  
  - Independent installations (e.g., `install_font` and `install_raster`) may be reordered, but dependencies must be resolved (CU12-R06).  

## **Action Guidance**  
- **Prioritize Required Output**: Focus on achieving `export_ready` by installing its prerequisites in sequence.  
- **Use `inspect` Before Each Step**: Confirm available outputs before installing components to avoid voiding the image.  
- **Avoid Redundant Steps**: Do not install components not required for the target output (e.g., `install_preview` unless `preview_ready` is needed).  
- **Handle Failures**: If a component fails due to missing prerequisites, revisit the dependency chain and install missing components.  

## **Caveats**  
- This skill applies to the observed trajectory where `export_ready` depends on the sequence `runtime → glyph → font → layout → pdf → export`.  
- Other valid paths may exist, but this instance’s constraints (e.g., starting with no components) limit options.  
- Unresolved dependencies (e.g., `pdf_ready` prerequisites) may require additional steps in new contexts.