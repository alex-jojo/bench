# Export, Preview, and Print Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components with their prerequisites (Text, Layout) to fulfill the workstation delivery target of having `export_ready`, `preview_ready`, and `print_ready`.

## Possible Strategies
1. **Install Text Dependencies**: Use the validated `runtime_ready → glyph_ready → font_ready → text_ready` sequence to ensure prerequisites for Layout and Print.
2. **Install Layout**: Required before Print.
3. **Install Print**: Depends on Layout and Text.
4. **Install Export and Preview**: Direct installations as they are explicitly required.

## Retrieved Lessons
- **runtime-glyph-font-text-installation**: Installs Text via sequence (runtime → glyph → font → text).  
- **dependency-cu08-cu08-r14**: Print requires Layout after Text.  
- **dependency-cu08-cu08-r11**: Preview can be installed directly if required.  

## Execution Checklist
1. **Check Text Readiness**:  
   - If `text_ready` is not in `available_outputs`, install via `runtime-glyph-font-text-installation` (uses existing `runtime_ready`, `font_ready`, `glyph_ready`).  
   - Verify `text_ready` is present after installation.  

2. **Install Layout**:  
   - Execute `install_layout` to produce `layout_ready`.  
   - Confirm `layout_ready` is in `available_outputs`.  

3. **Install Print**:  
   - Execute `install_print` to produce `print_ready`.  
   - Verify `print_ready` is in `available_outputs`.  

4. **Install Export**:  
   - Execute `install_export` to produce `export_ready`.  
   - Confirm `export_ready` is in `available_outputs`.  

5. **Install Preview**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Verify `preview_ready` is in `available_outputs`.  

6. **Submit Installation**:  
   - Execute `submit_installation` only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed.  

## Cautions
- **Dependency Order**: Text must be installed before Layout, which must be installed before Print.  
- **Work Unit Limits**: Ensure sufficient work units (starting with 11, 13 calls allowed).  
- **No Redundant Installs**: Avoid installing unnecessary components (e.g., `font_ready` is already present).  
- **Submission Validation**: Submit only when all required outputs are confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.