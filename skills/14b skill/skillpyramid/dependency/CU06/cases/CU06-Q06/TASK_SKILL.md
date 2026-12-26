# Install Missing Components for Export, Preview, and Print  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install the Export, Preview, and Print components (`export_ready`, `preview_ready`, `print_ready`) when the work image already contains `font_ready`, `glyph_ready`, and `runtime_ready`.  

## Possible Strategies  
1. Use `inspect` to confirm existing components (`font_ready`, `glyph_ready`, `runtime_ready`) are present.  
2. Sequentially install missing components (`export_ready`, `preview_ready`, `print_ready`) using their respective installation tools.  
3. Submit only after all required outputs are explicitly ready.  

## Retrieved Lessons  
- **dependency-cu06-cu06-r02**: Leverage shared dependency validation logic to ensure prerequisites for `export_ready` are met (e.g., `font_ready`, `glyph_ready`, `runtime_ready`).  
- **dependency-cu06-cu06-r13**: Use sequential installation for `print_ready`, ensuring no missing prerequisites.  
- **validate-and-install-dependency-chain**: Validate prerequisites before installing target components, even if the shared skill is not directly callable.  

## Execution Checklist  
1. **Inspect** to confirm `font_ready`, `glyph_ready`, and `runtime_ready` are present in `available_outputs`.  
2. **Install Export**: If `export_ready` is not present, execute `install_export`.  
3. **Install Preview**: If `preview_ready` is not present, execute `install_preview`.  
4. **Install Print**: If `print_ready` is not present, execute `install_print`.  
5. **Submit**: Once all of `export_ready`, `preview_ready`, and `print_ready` are confirmed in `available_outputs`, execute `submit_installation`.  

## Cautions  
- Installing a component with unmet prerequisites will void the image. Ensure all dependencies (e.g., `font_ready`, `glyph_ready`, `runtime_ready`) are already present.  
- Each installation consumes one work unit. Prioritize sequential installation to avoid resource exhaustion.  
- Submit only after all required outputs are explicitly ready.  

Current observations and environment feedback always override this skill.