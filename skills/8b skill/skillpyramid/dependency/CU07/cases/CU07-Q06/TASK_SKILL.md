# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components in the correct sequence to meet the target of having `export_ready`, `preview_ready`, and `print_ready` outputs, leveraging shared prerequisite workflows and ensuring resource constraints are respected.

## Possible Strategies
1. **Install Prerequisites**: Install missing components (text, layout, raster, pdf) required for Export, Preview, and Print workflows.
2. **Install Export**: Use the validated sequence from `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` → `pdf_ready` → `export_ready`.
3. **Install Print**: Depends on `export_ready` being installed first.
4. **Install Preview**: Requires `layout_ready`, `export_ready`, or other unlisted components; ensure prerequisites are met before installation.
5. **Submit**: Confirm all required outputs are ready and submit the installation.

## Retrieved Lessons
- **dependency-cu07-cu07-r01**: Export requires a sequential installation of glyph → font → text → layout → raster → pdf → export. Starting stock includes `font_ready` and `glyph_ready`, so text, layout, raster, and pdf must be installed.
- **dependency-cu07-cu07-r14**: Print depends on `export_ready` being installed first.
- **dependency-cu07-cu07-r12**: Preview installation requires unlisted prerequisites like `layout_ready` or `export_ready`; ensure these are installed before attempting `preview_ready`.

## Execution Checklist
1. **Verify Starting Stock**: Confirm `font_ready`, `glyph_ready`, and `runtime_ready` are present.  
2. **Install Text**: Use `install_text` to produce `text_ready` (prerequisite for export).  
3. **Install Layout**: Use `install_layout` to produce `layout_ready` (prerequisite for export and preview).  
4. **Install Raster**: Use `install_raster` to produce `raster_ready` (prerequisite for export).  
5. **Install PDF**: Use `install_pdf` to produce `pdf_ready` (prerequisite for export).  
6. **Install Export**: Use `install_export` to produce `export_ready` (required for print and preview).  
7. **Install Print**: Use `install_print` to produce `print_ready` (depends on `export_ready`).  
8. **Install Preview**: Use `install_preview` to produce `preview_ready` (requires `layout_ready` or `export_ready`).  
9. **Submit Installation**: Use `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are ready.  

## Cautions
- **Prerequisite Checks**: Missing or reordered components void the image. Always verify `text_ready`, `layout_ready`, and `export_ready` before installing `preview_ready` or `print_ready`.  
- **Work Unit Limits**: 11 work units are available. Each installation step consumes 1 unit; ensure sufficient units for all steps.  
- **Resource Constraints**: Do not install duplicate components or skip steps in the sequential workflow.  
- **Submission Timing**: Submit only when all required outputs are confirmed ready.  
Current observations and environment feedback always override this skill.