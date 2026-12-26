

# Markdown Skill: Component Installation and Submission for Target Output

## Application Procedure  
1. **Inspect Initial State**: Use `inspect` to confirm `available_outputs` and starting_stock.  
2. **Install Required Components**: Follow the dependency sequence to install all prerequisites for the target output.  
3. **Verify Availability**: Ensure all required outputs (e.g., `export_ready`, `font_ready`) are present in `available_outputs`.  
4. **Submit Installation**: Use `submit_installation` only when all requested outputs are confirmed.  

---

## Conditional Rules  
### **Dependency Order**  
- **Runtime** must be installed first for `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, `print_ready`, `screen_ready`, and `text_ready`.  
- **Glyph** requires `runtime_ready` and must be installed before `font_ready`.  
- **Font** requires `runtime_ready` and `glyph_ready`.  
- **Layout** requires `font_ready`, `glyph_ready`, and `text_ready` (or `runtime_ready` and `glyph_ready` in some cases).  
- **PDF** requires `layout_ready` and `font_ready`.  
- **Export** requires `pdf_ready`, `layout_ready`, and `runtime_ready`.  
- **Print** requires an untested prerequisite (e.g., `raster_ready` or `preview_ready`).  
- **Preview** requires `layout_ready`.  
- **Raster** requires `layout_ready`, `text_ready`, `glyph_ready`, and `font_ready`.  
- **Screen** requires `text_ready`, `layout_ready`, or other untested dependencies.  
- **Text** requires `runtime_ready`, `glyph_ready`, and `font_ready`.  

### **Submission Condition**  
- Submit only when **all required outputs** (e.g., `export_ready`, `font_ready`) are explicitly in `available_outputs`.  
- Avoid submitting if any prerequisites are missing (e.g., `missing_processing_prerequisite`).  

### **Resource Management**  
- Track work units: Each installation consumes 1 unit.  
- Prioritize installations that do not deplete work units prematurely.  
- Reuse supplied outputs (e.g., `runtime_ready` from starting_stock).  

### **Error Handling**  
- If `install_export` or `install_print` fails due to `missing_processing_prerequisite`, prioritize installing untested dependencies (e.g., `layout_ready`, `text_ready`, or `raster_ready`).  
- Avoid installing non-essential components (e.g., `screen`, `preview`) after achieving the required output, as this voids the image.  

---

## Unresolved Cases  
1. **Dependency Ambiguity**:  
   - The exact prerequisites for `export_ready`, `print_ready`, and `screen_ready` are not definitively stated.  
   - `layout_ready` may be a prerequisite for `preview_ready`, `raster_ready`, and `screen_ready`, but this is unconfirmed.  

2. **Order Flexibility**:  
   - Some components (e.g., `font`, `glyph`) may be installed in any order if dependencies are satisfied.  
   - The sequence `runtime → glyph → font → layout → pdf → export` is empirically valid but not universally confirmed.  

3. **Unlisted Dependencies**:  
   - `print_ready` may depend on `preview_ready` or `raster_ready`, but these are not explicitly tested.  
   - `screen_ready` could require additional components not listed in the trajectory.  

4. **Submission Edge Cases**:  
   - Submitting with partial installations (e.g., `text_ready` alone) may succeed if the required_output is met, but this is not universally validated.  

---

## Preserved Alternatives  
- **Alternative Installation Paths**:  
  - `export_ready` could be installed independently if dependencies are met (e.g., `pdf_ready` and `layout_ready`).  
  - `preview_ready` may require `text_ready` in addition to `layout_ready`.  
- **Resource Constraints**:  
  - Work unit exhaustion could invalidate installations, but this is not tested in all scenarios.  

---

## Caveats  
- This skill is based on observed trajectories and does not generalize to all possible workflows.  
- Some dependencies (e.g., `print_ready` requiring `raster_ready`) remain untested and require further validation.  
- The order of installations for independent components (e.g., `font` and `glyph`) may vary without violating constraints.  

---  
**Note**: Always use `inspect` to verify `available_outputs` before installing components. Submit only when all required outputs are confirmed.