

```markdown
# Skill: Target-Oriented Component Installation with Dependency Validation  
**Application Procedure**:  
1. **Inspect Initial State**: Use `inspect` to determine `available_outputs` and `starting_stock`.  
2. **Identify Target Output**: Confirm the required output (e.g., `export_ready`, `layout_ready`, etc.) from the task.  
3. **Determine Dependency Chain**:  
   - For **export_ready**: Install `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export` (sequence from R01/R09).  
   - For **layout_ready**: Install `runtime`, `glyph`, `font`, `text`, then `layout` (R07).  
   - For **pdf_ready**: Install `runtime`, `glyph`, `font`, `text`, `layout`, then `pdf` (R09).  
   - For **preview_ready**: Install `runtime`, `glyph`, `font`, `text`, `raster`, `screen`, then `preview` (R11).  
   - For **print_ready**: Install `runtime`, `glyph`, `font`, `text`, `raster`, then `print` (R13).  
   - For **screen_ready**: Install `runtime`, `glyph`, `font`, `text`, `raster`, then `screen` (R17).  
   - For **text_ready**: Install `glyph`, `font`, then `text` (R19).  
   - For **font_ready**: Install directly if `runtime_ready` is present (R04).  
   - For **glyph_ready**: Install directly if `runtime_ready` is present (R05).  
4. **Install Missing Components**: Use `install_*` tools in the required sequence, reusing pre-supplied components (e.g., `runtime_ready`).  
5. **Validate Prerequisites**:  
   - If installing `export_ready`, ensure `layout_ready` and `pdf_ready` are installed (R02).  
   - If installing `preview_ready`, ensure `layout_ready` is installed (R12).  
   - If installing `pdf_ready`, ensure `layout_ready` and `text_ready` are installed (R10).  
6. **Submit When Ready**: Use `submit_installation` only when the target output is in `available_outputs` and no prerequisites are missing.  

**Conditional Rules**:  
- **Dependency Enforcement**:  
  - `export_ready` requires `layout_ready` and `pdf_ready` (R02).  
  - `preview_ready` requires `layout_ready` (R12).  
  - `pdf_ready` requires `layout_ready` and `text_ready` (R10).  
  - `screen_ready` requires `raster_ready` (R17).  
  - `text_ready` requires `glyph_ready` and `font_ready` (R19).  
- **Direct Installation**:  
  - `font_ready` and `glyph_ready` can be installed directly if `runtime_ready` is available (R04/R05).  
  - Other components (e.g., `runtime`, `text`) may be installed independently but are not mandatory for all targets (R03).  
- **Resource Management**:  
  - Each installation consumes 1 work unit. Track remaining calls to avoid premature termination (R01).  
  - Submit only when all required outputs are available; do not submit prematurely (R01/R13).  

**Unresolved Cases**:  
- **Alternative Sequences**:  
  - Some components (e.g., `export_ready`) may have alternative dependency chains, but the observed success of the primary sequence supports its validity (R01/R09).  
  - `preview_ready` might require additional components (e.g., `raster_ready`) not tested in this case (R12).  
- **Hidden Dependencies**:  
  - `pdf_ready` may require unlisted prerequisites (e.g., `layout_ready` or `text_ready`) not explicitly defined (R10).  
  - `screen_ready` may depend on components not in the observed sequence (R17).  
- **Prerequisite Ambiguity**:  
  - The exact dependencies for `export_ready` and `preview_ready` are inferred but not explicitly stated in the rules (R02/R12).  

**Caveats**:  
- A single successful trajectory cannot confirm all possible sequences. Other orders may work if dependencies are satisfied.  
- Direct installation of components (e.g., `font_ready`) is valid in this context but may require prerequisites in other workflows (R03/R04).  
- Submission voids the image if any prerequisite is missing, so always validate dependencies before finalizing (R02/R12).  

**Example Workflow for `export_ready`**:  
1. Inspect `available_outputs` to confirm `runtime_ready` is present.  
2. Install `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready` in sequence.  
3. Install `export_ready`.  
4. Submit when `export_ready` is in `available_outputs`.  
```