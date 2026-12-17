

### Reusable Skill: Component Installation Sequence with Prerequisite Checks

**Rules:**  
1. **Runtime Dependency:** Always install `runtime_ready` first as a foundational component.  
2. **Sequential Prerequisites:** Install components in the order: `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, and finally the target component (e.g., `export`, `font`, `layout`, etc.).  
3. **Skip Existing Components:** If a component is already present in `starting_stock` or previously installed, skip it.  
4. **Submit Only When Ready:** Submit after all required components for the target output are installed.  

**Applicability:**  
- Works for all target components (e.g., `export`, `font`, `layout`, `pdf`, etc.) where prerequisites follow the sequence above.  
- Ensures no missing prerequisites (e.g., `CU08-R01` succeeds by installing all prior components before `export`).  

**Unresolved Cases:**  
- **Exceptions:** Some components (e.g., `glyph` in `CU08-R05`) may require fewer steps. However, the sequence ensures robustness for most cases.  
- **Order Flexibility:** Independent installations (e.g., `install_screen` in `CU08-R06`) may be reordered, but the core sequence remains critical for success.  

**Example:**  
For `export_ready`:  
1. Install `runtime_ready` (if missing).  
2. Install `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, `pdf_ready` in order.  
3. Install `export_ready`.  
4. Submit.  

**Counterexamples:**  
- `CU08-R02` fails because `export` is installed before `text_ready`.  
- `CU08-R04` fails due to missing `pdf_ready` prerequisite.  

This skill balances observed patterns with flexibility for edge cases, ensuring minimal calls and avoiding voided installations.