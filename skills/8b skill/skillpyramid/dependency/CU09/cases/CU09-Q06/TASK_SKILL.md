# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation requirements while validating prerequisites and managing work units efficiently.

## Possible Strategies
Install prerequisite components (text, screen, layout, pdf) first to satisfy dependencies for Export, Preview, and Print. Validate each prerequisite before installation to avoid voiding the image.

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm dependencies before installing components (e.g., `text_ready`, `screen_ready` for `preview_ready`).
- **Sequential Installation**: Install components in dependency order to avoid irreversible failures (e.g., `layout_ready` before `export_ready`).
- **Work Unit Management**: Track remaining work units to ensure installations fit within the budget (11 units available).

## Execution Checklist
1. **Check Prerequisites for Preview**:  
   - Use `inspect` to confirm `text_ready` and `screen_ready` are missing.  
   - Install `text_ready` via `install_text`.  
   - Install `screen_ready` via `install_screen`.  

2. **Check Prerequisites for Export**:  
   - Use `inspect` to confirm `layout_ready` and `pdf_ready` are missing.  
   - Install `layout_ready` via `install_layout`.  
   - Install `pdf_ready` via `install_pdf`.  

3. **Install Required Components**:  
   - Install `export_ready` via `install_export`.  
   - Install `preview_ready` via `install_preview`.  
   - Install `print_ready` via `install_print`.  

4. **Submit Work Order**:  
   - Use `submit_installation` to finalize the workstation once all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.

## Cautions
- **Avoid Reinstalling**: Installing already-ready components (e.g., `font_ready`, `glyph_ready`) will void the image.  
- **Validate Dependencies**: Always use `inspect` to verify prerequisites before installation.  
- **Work Unit Limits**: 11 work units are available; ensure installations fit within the budget.  
- **Order Sensitivity**: Install components in dependency order to prevent irreversible failures.  

Current observations and environment feedback always override this skill.