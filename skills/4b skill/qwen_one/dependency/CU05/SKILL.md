

**Skill: Install Required Component After Prerequisites**  
**Applicability:** Install the target component only after all prerequisite components (observed in successful trajectories) are installed.  

**Rules:**  
1. **Prerequisite Order:** Install the target component only after all components installed before it in successful trajectories (e.g., `runtime_ready`, `glyph_ready`, `font_ready`, etc.).  
2. **Avoid Premature Installation:** Do not install the target component if any prerequisite is missing (e.g., `export_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, etc.).  
3. **Reuse Components:** Reuse already installed components (e.g., `runtime_ready`) to minimize calls.  

**Unresolved Cases:**  
- **Dependencies:** If the target component depends on a subset of components (e.g., `font_ready` depends only on `runtime_ready`), prioritize installing those.  
- **Conflicting Paths:** If multiple paths exist to meet prerequisites, choose the one with the fewest steps (e.g., install `runtime_ready` first, then `glyph_ready`, then `font_ready`).  

**Example:**  
For `export_ready`, install `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready` in sequence before installing `export_ready`.  

**Validation:**  
- **Success:** Trajectories where the target component is installed after all prerequisites (e.g., CU05-R01, CU05-R03).  
- **Failure:** Trajectories where the target component is installed prematurely (e.g., CU05-R02, CU05-R04).  

**Action:** Always inspect available outputs to confirm prerequisites are met before installing the target component.