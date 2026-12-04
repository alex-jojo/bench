# Print Installation Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install the Print component (`print_ready`) after verifying all required dependencies, including runtime, glyph, font, text, and raster components  

## Possible Strategies  
Verify prerequisites using the `inspect` tool, install missing dependencies in sequence, and install the Print component only when all dependencies are satisfied. Submit immediately after achieving `print_ready`.  

## Retrieved Lessons  
- **prerequisite-verification-sequence**: Always verify dependencies before installing a component to avoid voiding the image.  
- **dependency-cu10-cu10-r13**: Print installation requires runtime, glyph, font, text, and raster components to be ready.  

## Execution Checklist  
1. Use `inspect` to confirm available_outputs and remaining resources.  
2. Check if `font_ready`, `text_ready`, and `raster_ready` are present in available_outputs.  
   - If missing, install them in sequence using `install_font`, `install_text`, and `install_raster`.  
3. Verify all dependencies (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`) are present.  
4. Execute `install_print` to achieve `print_ready`.  
5. Use `submit_installation` when `print_ready` is confirmed in available_outputs.  

## Cautions  
- Installing `print_ready` without confirming all dependencies (`font_ready`, `text_ready`, `raster_ready`) will void the image.  
- Do not install components already present in available_outputs (e.g., `runtime_ready`, `glyph_ready`).  
- Ensure sufficient work units remain for each installation step.  

Current observations and environment feedback always override this skill.