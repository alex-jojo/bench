

### Reusable Skill: Component Installation Sequence with Prerequisite Dependencies

#### **Supported Rules**
1. **Prerequisite Order**:  
   Install components in the sequence:  
   `runtime → glyph → font → text → layout → pdf → [target_component]`.  
   This ensures all dependencies for the target component are met.  
   - **Runtime** is always the first prerequisite.  
   - **Glyph** is required for `font`, `text`, `layout`, `pdf`, and `export`.  
   - **Font** is required for `text`, `layout`, `pdf`, and `export`.  
   - **Text** is required for `layout`, `pdf`, and `export`.  
   - **Layout** is required for `pdf` and `export`.  
   - **PDF** is required for `export`.  

2. **Reuse Existing Components**:  
   If a prerequisite is already present in `starting_stock` or previously installed, skip it.  
   - Example: If `runtime` is pre-installed (e.g., in `CU03-R02`), proceed to install `glyph` next.  

3. **Independent Installations**:  
   Install components in parallel if they are not prerequisites for each other (e.g., `screen` or `raster` may be installed independently).  

4. **Submission Condition**:  
   Submit only after all required outputs (including the target component) are installed.  

---

#### **Unresolved Cases**
- **Ambiguity in Dependencies**:  
  Some components (e.g., `preview`, `print`, `screen`) have non-standard prerequisites (e.g., `raster`, `screen`). These require explicit checks for their dependencies.  
  - Example: `preview` may require `raster` and `screen` (as seen in `CU03-R16`).  

- **Missing Prerequisites**:  
  If a prerequisite is missing (e.g., `font` missing in `CU03-R02`), the target component installation fails.  

---

#### **Application Example**
For a target like `export`:  
1. Install `runtime` (if not present).  
2. Install `glyph` (if not present).  
3. Install `font` (if not present).  
4. Install `text` (if not present).  
5. Install `layout` (if not present).  
6. Install `pdf` (if not present).  
7. Install `export`.  
8. Submit.  

This sequence avoids errors like `missing_processing_prerequisite` (e.g., `CU03-R02`).  

---

#### **Key Observations**
- **Critical Path**: All successful installations followed the `runtime → glyph` sequence.  
- **Failure Patterns**: Missing prerequisites (e.g., `font` in `CU03-R02`) or incorrect order (e.g., installing `export` before `pdf` in `CU03-R04`) caused failures.  
- **Efficiency**: Reusing existing components (e.g., `runtime` in `CU03-R02`) reduces steps.  

This skill ensures minimal calls by prioritizing dependencies and reusing pre-installed components.