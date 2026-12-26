

### Skill: Component Installation Sequence for Target Component

**Supported Rules:**
1. **Prerequisite Order**: Install components in the sequence `runtime → glyph → font → text → layout → pdf → [target]` (adjust based on target).  
   - Example: For `export`, install `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`.  
   - Example: For `font`, install `runtime`, `glyph`, then `font`.  
   - Example: For `screen`, install `runtime`, `glyph`, then `screen`.  

2. **Dependency Check**: Ensure all prerequisites for the target component are installed before attempting installation.  
   - Missing prerequisites (e.g., `font` before `layout`) cause `candidate_void` failures.  

3. **Reuse Existing Outputs**: Skip components already present in `starting_stock` (e.g., `runtime` in `CU04-R02`).  

4. **Submission Condition**: Submit only when all required outputs (including the target) are installed.  

**Unresolved Cases**:  
- **Ambiguity in Sequences**: Some components (e.g., `raster`, `print`, `preview`) may have unique prerequisite chains not fully observed.  
- **Optional Components**: Cases like `screen` or `preview` may require additional steps (e.g., `screen` → `preview`) not explicitly tested.  

**Observations**:  
- Successful workflows follow strict prerequisite order.  
- Failed workflows (e.g., `CU04-R02`, `CU04-R04`) skipped required steps (e.g., `font`, `text`, `layout`).  
- `inspect` is optional but useful for verifying prerequisite availability.  

**Applicability**:  
- Use this skill for any target component requiring a chain of dependencies.  
- Adjust the sequence based on the target (e.g., `print` requires `raster` after `pdf`).  

**Example**:  
For `layout` installation:  
1. Install `runtime`, `glyph`, `font`, `text`.  
2. Install `layout`.  
3. Submit.  

This ensures all prerequisites are met, avoiding `candidate_void` failures.