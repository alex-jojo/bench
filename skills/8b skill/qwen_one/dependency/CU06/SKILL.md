

### Skill: Sequential Component Installation with Prerequisite Dependencies

**Supported Rules:**  
1. **Dependency Chain:** Install components in the fixed sequence:  
   `runtime → glyph → font → text → layout → pdf → export`.  
   Each component requires all preceding components in this sequence to be installed first.  

2. **Prerequisite Check:**  
   - If a prerequisite component is missing, installation of the target component fails.  
   - If a prerequisite is already present (e.g., from `starting_stock`), it can be skipped.  

3. **Independent Reordering:**  
   - Non-sequential components (e.g., `install_screen`, `install_print`) are not part of the dependency chain and can be installed independently if their prerequisites are met.  

**Applicability:**  
- Applies to all components in the chain (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, `export`).  
- Fails for components outside the chain (e.g., `install_screen`, `install_print`) if prerequisites are unmet.  

**Unresolved Cases:**  
- **Non-Chain Components:** For components like `install_screen` or `install_print`, dependencies are not explicitly defined in the training data. These may require separate rules or inspections to identify prerequisites.  
- **Missing Prerequisites:** If a prerequisite is missing (e.g., `install_export` without `install_pdf`), the installation fails, but the exact missing component must be inferred via inspection.  

**Example:**  
To install `export_ready`, ensure `pdf_ready` is installed first. If `pdf_ready` is missing, the installation fails (as seen in `CU06-R02`).  

**Key Insight:**  
The dependency chain ensures that each component builds on prior installations, and skipping any step in the sequence invalidates the workflow. Inspections (`inspect`) may be needed to verify prerequisites before proceeding.