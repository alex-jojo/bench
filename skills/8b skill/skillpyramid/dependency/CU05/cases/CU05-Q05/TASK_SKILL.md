# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target output requirements while reusing available base components.

## Possible Strategies
1. Verify base components (font_ready, glyph_ready, runtime_ready) are present from starting stock
2. Install required components in sequence to achieve preview_ready and print_ready
3. Submit installation when both target outputs are available

## Retrieved Lessons
- Use base components as prerequisites (font_ready, glyph_ready, runtime_ready)
- Sequential installation ensures dependency satisfaction
- Monitor work units and remaining calls to avoid exceeding limits

## Execution Checklist
- **Check Base Components**: Confirm font_ready, glyph_ready, and runtime_ready are available in available_outputs
- **Install Raster**: Install raster_ready to satisfy dependencies for print_ready (required by dependency-cu05-cu05-r13)
- **Install Preview**: Use install_preview to achieve preview_ready
- **Install Print**: Use install_print to achieve print_ready
- **Submit Installation**: Call submit_installation when both preview_ready and print_ready are in available_outputs

## Cautions
- Installing already-ready components will void the image
- Ensure all prerequisites are met before installation
- Monitor work units (11 available) and remaining calls (13)
- Do not install components out of sequence
- Verify available_outputs after each installation step

Current observations and environment feedback always override this skill.