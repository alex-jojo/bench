

```markdown
# CU03 Installation Skill: Component Dependencies and Execution Sequence

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to determine `available_outputs`, `starting_stock`, and `remaining_work_units`.  
2. **Identify Target Output**: Confirm the required output (e.g., `export_ready`, `layout_ready`, `print_ready`).  
3. **Install Required Components**:  
   - Install only the components explicitly needed for the target output.  
   - Check prerequisites using `inspect` before installing.  
   - Reorder independent installations (e.g., `font`, `glyph`, `runtime`) as needed.  
4. **Submit When Ready**: Use `submit_installation` only when all requested outputs are in `available_outputs`.  

---

## Conditional Rules

### General Installation Rules
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image.  
- **Reuse Supplies**: Reuse `starting_stock` components.  
- **Work Unit Cost**: Each installation attempt costs 1 work unit.  

### Component-Specific Rules

#### 1. **Export Ready (`export_ready`)**  
- **Direct Installation**: Install `install_export` directly if no prerequisites are required.  
- **No Dependencies**: Evidence shows `export_ready` can succeed without `layout_ready`, `pdf_ready`, or other components.  
- **Exception**: If `install_export` fails, check for unlisted prerequisites (e.g., `runtime_ready`).  

#### 2. **Font Ready (`font_ready`)**  
- **Direct Installation**: Install `install_font` directly if no prerequisites are required.  
- **Prerequisite**: `runtime_ready` is present in starting stock but not strictly required for `font_ready`.  
- **Exception**: If `font_ready` fails, verify `runtime_ready` is available.  

#### 3. **Glyph Ready (`glyph_ready`)**  
- **Direct Installation**: Install `install_glyph` directly.  
- **No Dependencies**: Success without `runtime_ready` or other components.  
- **Exception**: If `glyph_ready` fails, check for unlisted prerequisites.  

#### 4. **Layout Ready (`layout_ready`)**  
- **Dependency Chain**: Install `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready` in sequence.  
- **Critical Prerequisites**: `text_ready` is explicitly required for `layout_ready`.  
- **Failure**: Installing `layout` without `text_ready` voids the image.  

#### 5. **Print Ready (`print_ready`)**  
- **Dependency Chain**: Install `glyph_ready`, `font_ready`, `raster_ready` in sequence.  
- **No PDF Dependency**: `print_ready` succeeds without `pdf_ready`.  
- **Exception**: If `print_ready` fails, verify `raster_ready` is installed.  

#### 6. **Preview Ready (`preview_ready`)**  
- **Dependency Chain**: Install `runtime_ready`, `font_ready`, `glyph_ready`, `raster_ready`, `screen_ready` in sequence.  
- **Failure**: Missing any prerequisite (e.g., `layout_ready`) voids the image.  
- **Exception**: If `preview_ready` fails, check for unlisted dependencies.  

#### 7. **Raster Ready (`raster_ready`)**  
- **Direct Installation**: Install `install_raster` directly if no prerequisites are required.  
- **No Dependencies**: Success without `runtime_ready`, `glyph_ready`, or `font_ready`.  
- **Exception**: If `raster_ready` fails, verify `starting_stock` includes required components.  

#### 8. **Screen Ready (`screen_ready`)**  
- **Dependency Chain**: Install `runtime_ready`, `glyph_ready`, `font_ready`, `raster_ready` in sequence.  
- **Failure**: Missing any prerequisite (e.g., `text_ready`) voids the image.  
- **Exception**: If `screen_ready` fails, check for unlisted dependencies.  

#### 9. **Text Ready (`text_ready`)**  
- **Dependency Chain**: Install `glyph_ready`, `font_ready`, then `text_ready` in sequence.  
- **Failure**: Missing `font_ready` or `glyph_ready` voids the image.  
- **Exception**: If `text_ready` fails, verify prerequisites.  

#### 10. **PDF Ready (`pdf_ready`)**  
- **Dependency Chain**: Install `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready` in sequence.  
- **Failure**: Missing any prerequisite (e.g., `layout_ready`) voids the image.  
- **Exception**: If `pdf_ready` fails, check for unlisted dependencies.  

---

## Unresolved Cases

1. **Preview Dependency Ambiguity**:  
   - The exact prerequisite for `preview_ready` (e.g., `layout_ready`, `print_ready`, or another component) is unresolved.  

2. **Export Prerequisite Uncertainty**:  
   - While `export_ready` succeeded without dependencies, it may require unlisted components in other scenarios.  

3. **Layout Dependency Scope**:  
   - Whether `layout_ready` requires `text_ready` or other components (e.g., `print_ready`) remains untested.  

4. **Font/Text Prerequisites**:  
   - The role of `runtime_ready` in enabling `font_ready` or `text_ready` is implicit and unverified.  

5. **Component Order Flexibility**:  
   - Some components (e.g., `font`, `glyph`, `runtime`) may be reordered without affecting success, but this is not universally confirmed.  

---

## Notes
- **Conflict Resolution**: Rules apply under specific conditions. For example, `export_ready` can be installed directly, but `preview_ready` requires a dependency chain.  
- **Generalization**: Avoid assuming dependencies unless explicitly stated in the evidence.  
- **Submission Safety**: Submit only when all required outputs are in `available_outputs` to avoid invalidation.  
```