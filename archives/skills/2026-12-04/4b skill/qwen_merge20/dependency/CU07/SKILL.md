

```markdown
# Skill: CU07 Installation Guidance

## Application Procedure

1. **Inspect** the current image to determine available outputs and missing components.
2. **Install components** in the required sequence to achieve the target output, ensuring all prerequisites are met.
3. **Submit** the work order once all required outputs are ready.

## Conditional Rules

### 1. **Font Ready (`font_ready`)**  
- **Prerequisites**: `runtime_ready`, `glyph_ready`  
- **Action**: Install `install_font` after `runtime` and `glyph` are installed.  
- **Note**: If `runtime` or `glyph` are missing, install them first.  

### 2. **Layout Ready (`layout_ready`)**  
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`  
- **Action**: Install `install_layout` after all four prerequisites are installed.  
- **Note**: If any prerequisite is missing, install it first.  

### 3. **Export Ready (`export_ready`)**  
- **Direct Installation**: Install `install_export` directly if no prerequisites are required.  
- **Prerequisite Check**: If `layout_ready` is missing (as per some cases), install it first.  
- **Note**: There is uncertainty about whether `layout_ready` is a prerequisite for `export_ready`.  

### 4. **PDF Ready (`pdf_ready`)**  
- **Prerequisites**: `layout_ready`  
- **Action**: Install `install_pdf` after `layout_ready` is installed.  
- **Note**: If `layout_ready` is missing, install it first.  

### 5. **Preview Ready (`preview_ready`)**  
- **Prerequisites**: `layout_ready`  
- **Action**: Install `install_preview` after `layout_ready` is installed.  
- **Note**: If `layout_ready` is missing, install it first.  

### 6. **Print Ready (`print_ready`)**  
- **Prerequisites**: `layout_ready`  
- **Action**: Install `install_print` after `layout_ready` is installed.  
- **Note**: If `layout_ready` is missing, install it first.  

### 7. **Raster Ready (`raster_ready`)**  
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`  
- **Action**: Install `install_raster` after all prerequisites are installed.  
- **Note**: If any prerequisite is missing, install it first.  

### 8. **Screen Ready (`screen_ready`)**  
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`  
- **Action**: Install `install_screen` after all prerequisites are installed.  
- **Note**: If any prerequisite is missing, install it first.  

### 9. **Text Ready (`text_ready`)**  
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`  
- **Action**: Install `install_text` after `runtime`, `glyph`, and `font` are installed.  
- **Note**: If any prerequisite is missing, install it first.  

## Unresolved Cases

- **Export Ready (`export_ready`)**: There is uncertainty about whether `layout_ready` is a prerequisite. The skill includes both possibilities:  
  - Install `install_export` directly if no prerequisites are required.  
  - Install `layout_ready` first if it is required (as per some cases).  

- **Preview Ready (`preview_ready`)**: The failure to install `preview_ready` in some cases was tied to a missing prerequisite (`layout_ready`), but the exact dependency is not fully documented.  

- **Print Ready (`print_ready`)**: The failure to install `print_ready` was due to a missing prerequisite, but the exact dependency is not specified in the tools.  

- **Raster Ready (`raster_ready`)**: The required sequence of installations is well-documented, but there is no evidence that alternative sequences could work.  

- **Screen Ready (`screen_ready`)**: The required sequence is confirmed, but there is no evidence that non-sequential installations could also work.  

## Key Notes

- **Single-Use Installation**: Installing a component that is already ready voids the image.  
- **Prerequisite Dependency**: Install components in the required order to avoid voiding the image.  
- **Submission**: Submit the work order only when all requested outputs are ready.  
- **Work Units**: Use work units only when available; installation attempts with no work units have no effect.  

This skill synthesizes the observed dependencies and unresolved cases from the sources, prioritizing clear, executable steps while acknowledging uncertainties in certain dependencies.
```