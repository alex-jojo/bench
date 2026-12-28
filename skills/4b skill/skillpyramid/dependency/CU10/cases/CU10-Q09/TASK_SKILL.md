# Install Preview and Print with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components in dependency order to achieve `preview_ready` and `print_ready`, leveraging existing components like `runtime_ready`, `font_ready`, and `glyph_ready`.

## Possible Strategies
1. Verify prerequisites for Preview (Layout, Screen) and Print (Layout, Screen).  
2. Install missing prerequisites in sequence.  
3. Install Preview and Print after dependencies are met.  
4. Submit when all target outputs are confirmed.

## Retrieved Lessons
- **dependency-cu10-cu10-r11**: Install Preview after Runtime, Glyph, Font, Layout, Screen.  
- **dependency-cu10-cu10-r13**: Install Print in sequence with runtime, glyph, font, layout, screen.  

## Execution Checklist
1. [inspect] Check available_outputs to confirm missing components (Layout, Screen).  
2. [install_layout] Install Layout if not already present.  
3. [install_screen] Install Screen if not already present.  
4. [install_preview] Install Preview after Layout and Screen.  
5. [install_print] Install Print after Layout and Screen.  
6. [submit_installation] Submit when `preview_ready` and `print_ready` are confirmed.  

## Cautions
- Missing prerequisites (e.g., Layout, Screen) void the image and end the order.  
- Install only missing components; avoid redundant installations.  
- Submit only when all requested outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed.  
- Work units are limited; prioritize critical installations.  

Current observations and environment feedback always override this skill.