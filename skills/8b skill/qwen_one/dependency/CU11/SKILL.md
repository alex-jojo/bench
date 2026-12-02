

### Skill: Installation Dependency Chain for Target Components

**Supported Rules**  
1. **Runtime First**: Always install `runtime_ready` as the first step.  
2. **Glyph Dependency**: Install `glyph_ready` after `runtime_ready`.  
3. **Font Requirement**: Install `font_ready` after `glyph_ready` for most targets (e.g., `export`, `pdf`, `screen`).  
4. **Layout and PDF Prerequisites**: Install `layout_ready` and `pdf_ready` sequentially after `font_ready` for `export`, `pdf`, and `screen`.  
5. **Target Installation**: Install the required component (e.g., `export`, `font`, `layout`) after completing the prerequisite chain.  
6. **Submission**: Submit only after all required outputs are available.  

**Applicability**  
- **Success Cases**: Trajectories like `CU11-R01` (export) and `CU11-R09` (pdf) follow this chain.  
- **Failure Cases**: Trajectories like `CU11-R02` (export) fail due to missing prerequisites (e.g., `font_ready`, `layout_ready`).  

**Unresolved Cases**  
- **Text Installation**: `CU11-R19` skips `layout` and `pdf`, suggesting `text_ready` may not require them.  
- **Screen Installation**: `CU11-R17` includes `pdf_ready` before `screen_ready`, but `CU11-R18` fails without `pdf_ready`.  

**Action Plan**  
- Verify prerequisite dependencies for each target via `inspect` before installation.  
- Reorder steps if starting stock includes pre-installed components (e.g., `runtime_ready` in `CU11-R02`).  
- Avoid installing the target component until all prerequisites in the chain are complete.  

**Example Workflow**  
1. `install_runtime` → 2. `install_glyph` → 3. `install_font` → 4. `install_layout` → 5. `install_pdf` → 6. `install_target` → 7. `submit_installation`.  

**Counterexamples**  
- `CU11-R04` fails to install `pdf_ready` due to missing `font_ready`.  
- `CU11-R16` fails to install `raster_ready` after `layout_ready` without `pdf_ready`.  

This skill balances observed patterns with flexibility for edge cases, ensuring minimal calls while avoiding irreversible failures.