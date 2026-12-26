

```markdown
# Skill: CU05 - Component Installation and Dependency Resolution

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm `starting_stock` and available outputs.  
2. **Install Required Components**: Follow the dependency chain to install components in the correct order.  
3. **Validate Dependencies**: Ensure all prerequisites for each component are installed before attempting installation.  
4. **Submit When Ready**: Call `submit_installation` only when all required outputs (e.g., `export_ready`, `print_ready`, etc.) are in `available_outputs`.  

## Conditional Rules
### 1. **Export Installation Dependency**
- **Rule**: `install_export` requires `layout_ready` to be present.  
- **Action**: If `layout_ready` is missing, install it before attempting `install_export`.  
- **Failure**: If `layout_ready` is absent, `install_export` will fail with `missing_processing_prerequisite`.  

### 2. **Glyph Installation Dependency**
- **Rule**: `install_glyph` requires `runtime_ready` to be installed first.  
- **Action**: Install `install_runtime` before `install_glyph` if `runtime_ready` is not in `starting_stock`.  

### 3. **Font Installation**
- **Rule**: `install_font` can be installed directly to produce `font_ready` without prerequisites.  
- **Action**: Install `install_font` independently if `font_ready` is the target output.  

### 4. **Text Installation**
- **Rule**: `install_text` is required to produce `text_ready`.  
- **Action**: Install `install_text` directly if `text_ready` is the target output.  

### 5. **Layout Installation**
- **Rule**: `layout_ready` depends on `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`.  
- **Action**: Install `text`, `font`, `glyph`, and `runtime` before `layout`.  

### 6. **PDF Installation**
- **Rule**: `pdf_ready` requires `layout_ready` and `text_ready` (confirmed by failure without these).  
- **Action**: Install `layout` and `text` before `pdf`.  

### 7. **Print Installation**
- **Rule**: `print_ready` depends on `raster_ready` and earlier components (`runtime`, `glyph`, `font`, `text`).  
- **Action**: Install `runtime`, `glyph`, `font`, `text`, `raster` in sequence before `print`.  

### 8. **Raster Installation**
- **Rule**: `raster_ready` depends on `layout_ready` and `text_ready`.  
- **Action**: Install `layout` and `text` before `raster`.  

### 9. **Screen Installation**
- **Rule**: `screen_ready` requires `raster_ready`, `text_ready`, and `font_ready`.  
- **Action**: Install `raster`, `text`, and `font` before `screen`.  

### 10. **Preview Installation**
- **Rule**: `preview_ready` requires an unconfirmed prerequisite (e.g., `layout_ready` or `raster_ready`).  
- **Action**: Avoid installing `preview` unless its dependency is explicitly confirmed.  

### 11. **General Dependency Chain**
- **Rule**: For components like `export`, `pdf`, `print`, and `screen`, install in the order:  
  `runtime → glyph → font → text → layout → raster → [target]`.  
- **Action**: Follow this sequence for guaranteed success in this instance.  

### 12. **Single-Use Constraint**
- **Rule**: Installing a component already in `available_outputs` voids the image.  
- **Action**: Only install components not already present.  

### 13. **Resource Management**
- **Rule**: Each installation consumes 1 work unit.  
- **Action**: Prioritize installing required components before submission to conserve work units.  

## Resolved Cases
- **Confirmed Dependencies**:  
  - `export_ready` → `layout_ready`  
  - `glyph_ready` → `runtime_ready`  
  - `layout_ready` → `text_ready`, `font_ready`, `glyph_ready`, `runtime_ready`  
  - `pdf_ready` → `layout_ready`, `text_ready`  
  - `print_ready` → `raster_ready`, `text_ready`, `font_ready`, `glyph_ready`, `runtime_ready`  
  - `raster_ready` → `layout_ready`, `text_ready`  
  - `screen_ready` → `raster_ready`, `text_ready`, `font_ready`  

- **Unconfirmed Dependencies**:  
  - `preview_ready` requires an unspecified component (e.g., `layout`, `raster`, or another).  
  - `font_ready` may or may not require `runtime` or `glyph` (evidence is inconclusive).  

## Unresolved Cases
1. **Alternative Sequences**:  
   - Other installation orders (e.g., skipping `layout` for `export`) may work but are untested.  
   - `pdf_ready` could depend on additional components not observed in this instance.  

2. **Generalization Limitations**:  
   - This skill applies to this instance only. Dependencies may vary in other work orders.  
   - Rules for `preview_ready` and `screen_ready` are instance-specific.  

3. **Missing Prerequisites**:  
   - The exact prerequisites for `preview_ready` and `screen_ready` remain undetermined.  

## Notes
- **Submission Validity**: Only submit when all required outputs (e.g., `export_ready`, `print_ready`) are in `available_outputs`.  
- **Failure Handling**: A failed installation voids the image. Reinstall components in the correct order to retry.  
- **Work Unit Constraints**: If work units are exhausted, installation fails. Prioritize critical components first.  

```