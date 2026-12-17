

### Skill: Component Installation Dependency Order  
**Supported Rules**:  
1. **Base Dependency Chain**: Install components in the order **runtime → glyph → font → text → raster → pdf → export** (for export-related tasks) or **runtime → glyph → font → layout → screen** (for layout/screen tasks).  
2. **Prerequisite Check**: Ensure all dependencies for the target component are installed before attempting to install it. Missing prerequisites (e.g., `font` for `export`) cause failures.  
3. **Reuse Existing Components**: Skip installing components already present in `starting_stock` (e.g., `runtime` in CU10-R02).  
4. **Independent Reordering**: Legal installations (e.g., `install_text` in CU10-R03) can be reordered if dependencies are met.  

**Unresolved Cases**:  
- **Ambiguity in Dependencies**: Some components (e.g., `layout`) require subsets of the chain (e.g., `runtime`, `glyph`, `font`), but the exact hierarchy for all components (e.g., `preview`, `print`) is not fully specified.  
- **Partial Overlaps**: Tasks like `install_screen` (CU10-R17) require `layout`, but the dependency chain for `layout` is not explicitly tied to other components in the main sequence.  

**Applicability**:  
- **Success**: Trajectories like CU10-R01 (export) and CU10-R03 (font) succeed by following the dependency chain.  
- **Failure**: Trajectories like CU10-R02 (export) fail due to missing prerequisites (e.g., `font`, `text`).  

**Action Plan**:  
Install components in the sequence **runtime → glyph → font → text → raster → pdf → [target]**, skipping existing components. Submit only after all required outputs are available.  

**Example**:  
For `export_ready`, install:  
`install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_raster` → `install_pdf` → `install_export` → `submit_installation`.  

**Note**: Deviations from this order (e.g., skipping `font` in CU10-R02) result in failures.