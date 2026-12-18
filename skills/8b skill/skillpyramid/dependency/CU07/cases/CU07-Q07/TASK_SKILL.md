# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components on a workstation and submit the image once both `export_ready` and `print_ready` outputs are available.

## Possible Strategies
1. Install `runtime` to establish foundational readiness.
2. Sequentially install prerequisite components (glyph, font, text, layout, raster, pdf) to satisfy dependencies for `export_ready`.
3. Install `print` after confirming `export_ready` is available.
4. Submit the image once both target outputs are ready.

## Retrieved Lessons
- **Runtime Readiness**: `runtime_ready` is a prerequisite for all component sequences (from `dependency-cu07-cu07-r19`).
- **Shared Prerequisite Sequence**: Glyph → font → text → layout → raster → pdf → export must be installed in order (from `dependency-cu07-cu07-r13` and `dependency-cu07-cu07-r01`).
- **Print Dependency**: `print_ready` requires `export_ready` as a prerequisite (from `dependency-cu07-cu07-r14`).

## Execution Checklist
1. **Install Runtime**:  
   - Use `install_runtime` to produce `runtime_ready`.  
   - Confirm `runtime_ready` is in `available_outputs`.  

2. **Install Prerequisite Components**:  
   - Install `glyph` → `font` → `text` → `layout` → `raster` → `pdf` → `export` in sequence.  
   - Each step must succeed; skipping or reordering voids the image.  
   - Confirm `export_ready` is in `available_outputs` after this sequence.  

3. **Install Print**:  
   - Use `install_print` to produce `print_ready`.  
   - Confirm `print_ready` is in `available_outputs`.  

4. **Submit Installation**:  
   - Use `submit_installation` only if both `export_ready` and `print_ready` are present.  
   - Ensure remaining work units are sufficient (minimum 2 units required for submission).  

## Cautions
- **Prerequisite Checks**: Installing components with missing prerequisites (e.g., `export` before `glyph`) voids the image.  
- **Work Unit Limits**: 11 units are available; 9 are consumed by installation steps (runtime, 7 prerequisites, print). Always verify remaining units before submission.  
- **No Parallel Installation**: Components must be installed in the exact sequence specified.  
- **Submission Only Once**: Submit only when both `export_ready` and `print_ready` are confirmed.  
Current observations and environment feedback always override this skill.