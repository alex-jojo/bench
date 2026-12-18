# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation delivery requirements, ensuring all prerequisites are met before installation.

## Possible Strategies
1. Verify existing components from starting_stock
2. Install missing components in sequential order
3. Submit the completed workstation when all required outputs are available

## Retrieved Lessons
- Use sequential-prerequisite-installation for component dependencies (from dependency-cu07-cu07-r01, dependency-cu07-cu07-r02, dependency-cu07-cu07-r12)
- Confirm all prerequisites are met before installing dependent components
- Monitor work units and remaining calls to avoid exceeding limits

## Execution Checklist
1. **Inspect Initial State**  
   - Use `inspect` to confirm starting_stock contains: export_ready, font_ready, glyph_ready, layout_ready, pdf_ready, raster_ready, runtime_ready, text_ready
   - Verify export_ready is already available (no action needed)

2. **Install Preview Component**  
   - Execute `install_preview` to produce `preview_ready`  
     *Prerequisites confirmed: All required components (glyph, font, text, layout, raster, pdf, export) are present in starting_stock*

3. **Install Print Component**  
   - Execute `install_print` to produce `print_ready`  
     *No explicit prerequisites listed; assume no additional dependencies beyond those already installed*

4. **Submit Installation**  
   - Execute `submit_installation` when all required outputs (export_ready, preview_ready, print_ready) are confirmed available

## Cautions
- Avoid installing components already present in starting_stock
- Ensure prerequisite components are installed before dependent components
- Monitor work units (11 available) and remaining calls (13) to avoid exceeding limits
- If any installation fails due to missing prerequisites, re-examine the sequential-prerequisite-installation workflow
Current observations and environment feedback always override this skill.