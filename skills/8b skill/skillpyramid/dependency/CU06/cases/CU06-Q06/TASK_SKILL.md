# Workstation Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components in sequential dependency order while managing work units and avoiding prerequisite violations.

## Possible Strategies
1. Verify starting_stock components (font_ready, glyph_ready, runtime_ready)
2. Install missing components in sequential order: text → layout → pdf → export → preview → print
3. Validate all required outputs are ready before submission

## Retrieved Lessons
- Use sequential-component-installation to ensure prerequisite order
- Verify dependencies before installation to avoid image voidance
- Manage work units efficiently (11 available)

## Execution Checklist
1. **Inspect Initial State**:  
   Use `inspect` to confirm starting_stock contains `font_ready`, `glyph_ready`, `runtime_ready` and no other installations

2. **Install Text Component**:  
   If `text_ready` not in `available_outputs`, execute `install_text` (costs 1 work unit)

3. **Install Layout Component**:  
   If `layout_ready` not in `available_outputs`, execute `install_layout` (costs 1 work unit)

4. **Install PDF Component**:  
   If `pdf_ready` not in `available_outputs`, execute `install_pdf` (costs 1 work unit)

5. **Install Export Component**:  
   If `export_ready` not in `available_outputs`, execute `install_export` (costs 1 work unit)

6. **Install Preview Component**:  
   If `preview_ready` not in `available_outputs`, execute `install_preview` (costs 1 work unit)

7. **Install Print Component**:  
   If `print_ready` not in `available_outputs`, execute `install_print` (costs 1 work unit)

8. **Submit Installation**:  
   When `export_ready`, `preview_ready`, and `print_ready` are confirmed in `available_outputs`, execute `submit_installation`

## Cautions
- Installing without verifying prerequisites voids the image
- Work units are limited (11 available); prioritize critical components first
- Components must be installed in legal sequence (runtime → glyph → font → text → layout → pdf → export → preview → print)
- Do not install unnecessary components (e.g., raster, screen) unless required
Current observations and environment feedback always override this skill.