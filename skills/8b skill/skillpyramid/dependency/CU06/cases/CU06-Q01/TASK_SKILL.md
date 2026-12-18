# Export and Preview Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components in the correct sequence while ensuring all prerequisite components are available, using the sequential dependency chain to avoid voiding the image.

## Possible Strategies
1. Verify starting_stock components (font_ready, glyph_ready, runtime_ready, text_ready) are present
2. Install required dependencies in sequential order: layout → pdf
3. Install target components: export → preview
4. Submit installation when both required outputs are complete

## Retrieved Lessons
- Use the sequential-component-installation pattern to ensure prerequisite order
- Verify dependency chain completeness before installing export_ready
- Reuse existing components from starting_stock to avoid redundant steps
- Monitor work units (11 available) and remaining calls (13)

## Execution Checklist
1. **Inspect Initial State**  
   - Confirm `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` are in `available_outputs`  
   - Check `work_units` (11 remaining) and `remaining_calls` (13)

2. **Install Layout Component**  
   - Execute: `install_layout`  
   - Verify: `layout_ready` appears in `available_outputs`  
   - Cost: 1 work unit  

3. **Install PDF Component**  
   - Execute: `install_pdf`  
   - Verify: `pdf_ready` appears in `available_outputs`  
   - Cost: 1 work unit  

4. **Install Export Component**  
   - Execute: `install_export`  
   - Verify: `export_ready` appears in `available_outputs`  
   - Cost: 1 work unit  

5. **Install Preview Component**  
   - Execute: `install_preview`  
   - Verify: `preview_ready` appears in `available_outputs`  
   - Cost: 1 work unit  

6. **Submit Installation**  
   - Execute: `submit_installation`  
   - Confirm: `export_ready` AND `preview_ready` are in `available_outputs`  
   - Cost: 0 work units  

## Cautions
- Do not install components with missing prerequisites (e.g., layout before text)
- Work units are limited (11 available); optimize installation order
- Submission requires both `export_ready` and `preview_ready` to be complete
- Installing a component with missing prerequisites permanently voids the image
- Use `inspect` after each installation to verify `available_outputs`
Current observations and environment feedback always override this skill.