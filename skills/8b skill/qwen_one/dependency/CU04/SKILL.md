

### Skill: Sequential Component Installation for Target Output

**Supported Rules:**
1. **Prerequisite Chain Installation**: To install a target component (e.g., `export_ready`, `font_ready`), install components in the fixed sequence:  
   `runtime → glyph → font → text → layout → pdf → [target]`.  
   This sequence ensures all prerequisites are met before the target component is installed.  
   - **Example**: For `export_ready`, install `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`.  
   - **Example**: For `font_ready`, install `runtime`, `glyph`, then `font`.

2. **Skip Preexisting Components**: If a component in the sequence is already present in `starting_stock` or previously installed, skip it.  
   - **Example**: If `runtime_ready` is already available, skip it when installing `glyph` or later components.

3. **Validation Check**: If any component in the sequence is missing, the target component cannot be installed.  
   - **Failure Case**: Installing `export` without `pdf` (e.g., in `CU04-R02`) results in a `missing_processing_prerequisite` error.

4. **Independent Reordering**: If the target component is not part of the full chain (e.g., `screen_ready`), install only the components required for its prerequisites.  
   - **Example**: For `screen_ready`, install `runtime`, `glyph`, then `screen` (if no further dependencies exist).

**Unresolved Cases:**
- **Ambiguity in Target-Specific Chains**: Some components (e.g., `preview_ready`, `print_ready`) may have unique prerequisite chains not fully inferred from the data.  
- **Partial Dependencies**: Cases like `CU04-R14` (installing `print_ready` after `font`, `glyph`, `runtime`) failed due to missing `layout` or `pdf`, indicating potential additional prerequisites.

**Application Guidance:**
- Always inspect `available_outputs` to skip preexisting components.  
- Submit only after installing all required components in the sequence.  
- Avoid installing components outside the chain unless explicitly validated (e.g., `screen` in `CU04-R17`).  

This skill ensures minimal calls by reusing existing outputs and adhering to prerequisite order, avoiding irreversible failures.