

### Installation Dependency Skill

**Rule 1: Runtime is a foundational prerequisite**  
- **Applicability**: All components (Export, Font, Glyph, Layout, PDF, Preview, Print, Raster, Screen, Text) require `runtime_ready` before installation.  
- **Evidence**: Trajectories like CU07-R01, CU07-R03, CU07-R05, and CU07-R19 show successful installations only after `runtime_ready` is established.  
- **Counterexample**: No direct counterexamples; all failed attempts (e.g., CU07-R02, CU07-R04) lacked `runtime_ready` or intermediate prerequisites.  

**Rule 2: Glyph → Font → Text → Layout → Raster → Screen is a sequential dependency chain**  
- **Applicability**: Components like `layout_ready`, `raster_ready`, `screen_ready`, and `text_ready` require prior installation of `glyph_ready`, `font_ready`, and `text_ready` in sequence.  
- **Evidence**:  
  - CU07-R01 (successful): Glyph → Font → Text → Layout → Raster → PDF → Export.  
  - CU07-R02 (failed): Directly installing `export_ready` without completing the chain.  
  - CU07-R11 (successful): Glyph → Font → Text → Layout → Screen → Preview.  
- **Counterexample**: CU07-R06 (failed): Installed `layout_ready` but skipped `screen_ready` before attempting `preview_ready`.  

**Rule 3: Target-specific prerequisites**  
- **Export**: Requires `layout_ready`, `raster_ready`, `pdf_ready`, and `text_ready` (CU07-R01).  
- **PDF**: Requires `layout_ready` and `raster_ready` (CU07-R09).  
- **Preview**: Requires `layout_ready` and `screen_ready` (CU07-R11).  
- **Print**: Requires `layout_ready` and `raster_ready` (CU07-R13).  
- **Evidence**: Failed attempts (e.g., CU07-R02, CU07-R04, CU07-R12) occurred when target components were installed before their prerequisites.  

**Rule 4: Inspect to validate prerequisites**  
- **Applicability**: Use `inspect` to confirm available outputs before installing components with potential prerequisites (e.g., `export_ready`, `pdf_ready`).  
- **Evidence**: CU07-R02 and CU07-R10 failed due to missing prerequisites despite installing intermediate components; inspection could have revealed this.  

**Unresolved Cases**  
- **Screen → Preview**: While `screen_ready` is a prerequisite for `preview_ready` (CU07-R11), no trajectory explicitly tests installing `preview_ready` without `screen_ready`.  
- **Text → Print**: `text_ready` is not explicitly listed as a prerequisite for `print_ready` (CU07-R13), but it may be indirectly required via `layout_ready`.  

**Action Plan**  
1. Install `runtime_ready` first.  
2. Sequentially install `glyph_ready`, `font_ready`, and `text_ready`.  
3. Install `layout_ready` and `raster_ready` before targeting `pdf_ready`, `export_ready`, or `print_ready`.  
4. Install `screen_ready` before targeting `preview_ready`.  
5. Use `inspect` to verify prerequisites for target components.  

**Goal Scope**  
- Minimize calls by reusing `starting_stock` outputs (e.g., `runtime_ready`).  
- Avoid voiding the image by ensuring all prerequisites are met before installing the target component.