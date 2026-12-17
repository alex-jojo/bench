

# Markdown Skill: Sequential Component Installation with Prerequisite Checks and Resource Management  

## Application Procedure  
1. **Inspect Initial State**: Use `inspect` to confirm `starting_stock` and available outputs.  
2. **Install Components in Order**: Follow the sequence `runtime → glyph → font → layout → pdf → export` to ensure prerequisite satisfaction.  
3. **Validate Prerequisites**: Before installing a component, confirm all dependencies (e.g., `layout` requires `font`, `pdf` requires `layout`, etc.) via `inspect`.  
4. **Track Work Units**: Each installation consumes 1 work unit; ensure remaining units (initial 11 → final 5) are sufficient.  
5. **Submit Only When Ready**: Submit after `export_ready` is installed and confirmed via terminal observation (`publication_accepted`).  

---

## Conditional Rules  
- **Component Dependencies**:  
  - `glyph_ready` requires `runtime_ready`.  
  - `font_ready` requires `glyph_ready`.  
  - `layout_ready` requires `font_ready`.  
  - `pdf_ready` requires `layout_ready`.  
  - `export_ready` requires `pdf_ready`.  
- **Submission Condition**: Submit only after `export_ready` is in `available_outputs` and `publication_accepted` is observed.  
- **Resource Management**:  
  - Each installation costs 1 work unit.  
  - Do not install components already in `available_outputs` to avoid voiding the image.  
- **Independent Installations**: Reorder non-sequential components (e.g., `install_print` before `install_text`) if dependencies are met.  

---

## Unresolved Cases  
1. **Alternative Orders**:  
   - Installing `layout` before `font` may work if dependencies exist, but this is untested.  
   - `export` could be installed earlier without prerequisites, but this risks voiding the image.  
2. **Unknown Dependencies**:  
   - `export_ready` may require components like `preview_ready` or `raster_ready` (not explicitly stated).  
   - `print_ready` could depend on `layout_ready` or `text_ready` (unconfirmed).  
3. **Generalization Risks**:  
   - The observed sequence does not guarantee success in all scenarios; dependencies may vary by starting stock.  
   - Some components (e.g., `preview`, `screen`) may have hidden prerequisites not covered in this skill.  

---

## Evidence-Based Guidance  
- **Success Conditions**:  
  - All components in the sequence must be installed in order to avoid voiding the image.  
  - Submit only after `export_ready` is confirmed.  
- **Failure Scenarios**:  
  - Missing prerequisites (e.g., installing `pdf` without `layout`) voids the image.  
  - Overusing work units (e.g., installing unnecessary components) risks resource exhaustion.  

---

## Preserved Alternatives  
- **Component-Specific Dependencies**:  
  - `font_ready` may require `runtime_ready` and `glyph_ready` (observed).  
  - `preview_ready` might need `layout_ready` or `print_ready` (untested).  
- **Resource Flexibility**:  
  - Prioritize critical components (e.g., `runtime`) early to avoid premature work unit depletion.  

---  

**Note**: This skill is context-specific to the observed trajectory. For new tasks, validate dependencies via `inspect` and adapt the sequence based on `available_outputs` and `starting_stock`.