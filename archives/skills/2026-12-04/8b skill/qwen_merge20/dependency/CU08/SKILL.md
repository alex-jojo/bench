

```markdown
# CU08 Skill: Component Installation and Prerequisite Management

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm `starting_stock` and available outputs (e.g., `runtime_ready`).  
2. **Install Required Components**: Follow the dependency sequence to install components that produce the target output (e.g., `export_ready`, `font_ready`, etc.).  
3. **Validate Prerequisites**: Ensure all prerequisites for a component are installed before attempting installation.  
4. **Avoid Redundant Steps**: Skip non-essential components unless explicitly required.  
5. **Submit Only When Ready**: Call `submit_installation` only when the required output is explicitly in `available_outputs` and no prerequisites are missing.  

---

## Conditional Rules
### 1. **Dependency Order for Export Ready**
- **Install Sequence**: Install `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, then `export` to achieve `export_ready`.  
- **Prerequisite**: `layout_ready` is **plausibly required** for `export_ready` (observed failure without it).  
- **Exception**: If `layout_ready` is already present, `export` can be installed directly.  

### 2. **Font and Text Dependencies**
- **Font Ready**: Requires `runtime_ready` and `glyph_ready` installed first.  
- **Text Ready**: Requires `font_ready` and `glyph_ready` installed first.  
- **Order Flexibility**: `runtime` and `glyph` can be installed in any order, but both must precede `font` or `text`.  

### 3. **Layout and Print Dependencies**
- **Print Ready**: Requires `layout_ready` installed first.  
- **Layout Ready**: Requires `runtime`, `glyph`, `font`, and `text` installed in any order.  

### 4. **Raster and PDF Dependencies**
- **Raster Ready**: Requires `layout_ready` and `text_ready` installed first.  
- **PDF Ready**: Requires `layout_ready`, `text_ready`, and `raster_ready` installed first.  

### 5. **Preview and Screen Dependencies**
- **Preview Ready**: Requires `layout_ready` or `export_ready` installed first (uncertain).  
- **Screen Ready**: Requires `runtime`, `glyph`, `font`, and `text` installed first.  

### 6. **General Rules**
- **Single-Use Installation**: Installing a component that is already ready or missing prerequisites voids the image.  
- **Work Unit Cost**: Each installation consumes 1 work unit; ensure sufficient units before proceeding.  
- **Submission Validity**: Only valid if all requested outputs (e.g., `export_ready`) are explicitly in `available_outputs`.  

---

## Unresolved Cases
1. **Export Dependency Uncertainty**:  
   - `layout_ready` is a **plausible prerequisite** for `export_ready`, but this is not definitively confirmed.  
   - Other components (e.g., `pdf_ready`, `raster_ready`) may also be required, but evidence is inconclusive.  

2. **Print Dependency Ambiguity**:  
   - `layout_ready` is a **suspected prerequisite** for `print_ready`, but the exact dependency remains untested.  
   - Other components (e.g., `preview_ready`, `screen_ready`) may also be required, but no evidence supports this.  

3. **Text and Font Flexibility**:  
   - The observed sequence (`glyph → font → text`) works, but alternative orders (e.g., `font → glyph → text`) may also succeed if dependencies are met.  

4. **Component Redundancy**:  
   - Installing non-essential components (e.g., `preview`, `screen`) may consume work units or create invalid dependencies, but this does not invalidate the task.  

5. **Missing Prerequisite Errors**:  
   - A `missing_processing_prerequisite` error does not definitively identify the missing component (e.g., `layout_ready`, `raster_ready`), requiring further testing.  

---

## Evidence-Ruled Out
- **Direct Export Installation**: Installing `export` without prior components does not void the image in this case, as observed in a successful trajectory.  
- **Runtime as Font Prerequisite**: `runtime_ready` is not a prerequisite for `font_ready` in this instance, as `font_ready` was installed independently.  
- **Font Dependency on Layout**: No evidence supports `layout_ready` as a prerequisite for `font_ready`.  

---

## Preserved Alternatives
- **Alternative Sequences**: Other installation orders (e.g., `layout → text → export`) may also work if dependencies are met.  
- **Unlisted Dependencies**: Some components (e.g., `preview_ready`, `raster_ready`) may be required for certain outputs, but this is not confirmed.  
- **Resource Constraints**: Work unit exhaustion or invalid actions (e.g., installing with missing prerequisites) may cause failures, but these are task-specific.  

``` 

This skill synthesizes all 20 source rules into a structured guide, balancing explicit dependencies with unresolved ambiguities. It prioritizes verified sequences and prerequisites while documenting uncertainties to avoid overgeneralization.