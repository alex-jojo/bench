# Export, Preview, and Print Installation Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install Export, Preview, and Print components on a workstation with font, glyph, and runtime already present, ensuring all prerequisites are met and minimizing resource usage.  

## Possible Strategies  
1. Use sequence management to validate installation order and dependencies.  
2. Install only missing components (Export, Preview, Print) in a validated sequence.  
3. Submit when all required outputs are confirmed.  

## Retrieved Lessons  
- **component-installation-sequence-management**: Ensures dependencies are validated before installation to avoid image voiding.  
- **dependency-cu07-cu07-r12**: Highlights the need to verify Preview's prerequisites (e.g., layout_ready) via sequence checks.  
- **dependency-cu07-cu07-r04**: Demonstrates prerequisite validation for font installation, ensuring runtime and glyph are present.  

## Execution Checklist  
1. **Inspect** available_outputs to confirm current state (font_ready, glyph_ready, runtime_ready are present).  
2. **Install Export** if not already present (export_ready).  
3. **Install Preview** if not already present:  
   - Ensure dependencies (e.g., layout_ready, screen_ready) are met via sequence management.  
   - If dependencies are missing, install them first (if allowed by task constraints).  
4. **Install Print** if not already present (print_ready).  
5. **Submit** when export_ready, preview_ready, and print_ready are all confirmed in available_outputs.  

## Cautions  
- Installing components with unmet prerequisites will permanently void the image.  
- Do not reinstall components already in available_outputs (e.g., font_ready, glyph_ready).  
- Each installation consumes 1 work unit and 1 call; prioritize efficiency.  
- If Preview installation fails, inspect error logs to identify missing prerequisites (e.g., layout_ready).  

Current observations and environment feedback always override this skill.