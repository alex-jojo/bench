

```markdown
# Skill: CU02 - Component Installation and Submission Protocol

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify `starting_stock` and `available_outputs`.  
2. **Install Required Components**: Follow the dependency chain to install components in the sequence:  
   `runtime → glyph → font → text → layout → pdf → export`.  
   - Install each component only if it is missing and not already ready.  
   - Reuse pre-installed components (e.g., `runtime_ready` from `starting_stock`).  
3. **Validate Prerequisites**: Before installing a component, ensure all its dependencies are present in `available_outputs`.  
4. **Submit When Ready**: Call `submit_installation` only when **all required outputs** (e.g., `export_ready`) are present in `available_outputs` and no prerequisites are missing.  

---

## Conditional Rules
### 1. **Dependency Chain Enforcement**  
- **Install in Order**:  
  - `runtime_ready` must be installed before `glyph_ready`.  
  - `glyph_ready` must be installed before `font_ready`.  
  - `font_ready` must be installed before `text_ready`.  
  - `text_ready` must be installed before `layout_ready`.  
  - `layout_ready` must be installed before `pdf_ready`.  
  - `pdf_ready` must be installed before `export_ready`.  
- **Failure Consequence**: Installing a component without its prerequisites voids the image and ends the order.  

### 2. **Prerequisite Validation**  
- **Check Before Installation**:  
  - Use `inspect` to confirm all dependencies (e.g., `layout_ready`, `font_ready`) are present before installing `pdf_ready` or `export_ready`.  
  - If a component like `preview_ready` is attempted but fails with `missing_processing_prerequisite`, it indicates missing dependencies (e.g., `layout_ready` or `text_ready`).  

### 3. **Submission Conditions**  
- **Submit Only When Complete**:  
  - `submit_installation` is valid **only** when all required outputs (e.g., `export_ready`) are in `available_outputs`.  
  - Submitting prematurely (e.g., before `pdf_ready`) results in irreversible failure.  

### 4. **Avoid Unnecessary Installations**  
- **Do Not Install Redundant Components**:  
  - Installing components like `preview_ready`, `print_ready`, or `screen_ready` unrelated to the required output (e.g., `export_ready`) risks voiding the image.  
  - Example: Installing `preview_ready` without `layout_ready` or `text_ready` causes failure.  

### 5. **Work Unit Management**  
- **Prioritize Critical Steps**:  
  - Use work units efficiently by installing only required components.  
  - Avoid installing non-essential components (e.g., `font_ready` for `export_ready`) if work units are limited.  

---

## Unresolved Cases
1. **Alternative Installation Orders**:  
   - Could `layout_ready` or `pdf_ready` be installed earlier if dependencies are met? The trajectory does not test this.  
   - Is `runtime_ready` strictly required for `glyph_ready`, or is its installation coincidental?  

2. **Prerequisite Ambiguity**:  
   - The exact prerequisites for `preview_ready`, `print_ready`, or `screen_ready` are unknown.  
   - Could `export_ready` be installed without `pdf_ready` if other dependencies are met?  

3. **Component Redundancy**:  
   - Are components like `glyph_ready` or `font_ready` strictly required for `export_ready`, or could they be omitted in other contexts?  

4. **Submission Edge Cases**:  
   - Does `submit_installation` require all components in `available_outputs` to be installed, or only the required output (e.g., `export_ready`)?  

---

## Evidence-Ruled Out Cases
- **Font Installation**: Installing `font_ready` without `runtime_ready` or `glyph_ready` causes failure.  
- **Preview Installation**: `preview_ready` requires unlisted dependencies (e.g., `layout_ready` or `text_ready`).  
- **Export Installation**: `export_ready` cannot be installed without `pdf_ready`, which depends on `layout_ready` and `text_ready`.  

---

## Supported Cases
- **Successful Trajectory**:  
  - Installing `runtime → glyph → font → text → layout → pdf → export` completes the task without voiding the image.  
  - `submit_installation` succeeds only when all required outputs are present.  
- **Failure Scenarios**:  
  - Attempting to install `preview_ready` without `layout_ready` or `text_ready` results in `missing_processing_prerequisite`.  
  - Installing non-essential components (e.g., `screen_ready`) without prerequisites voids the image.  

---

## Notes
- This skill assumes a linear dependency chain for `export_ready`. Other workflows may require different sequences.  
- All rules are based on the observed trajectory and cannot be generalized to all possible scenarios.  
- Use `inspect` after each installation step to validate `available_outputs` and avoid irreversible failures.
```