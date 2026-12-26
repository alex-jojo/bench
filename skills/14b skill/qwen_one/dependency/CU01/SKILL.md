

### Reusable Skill: Component Installation Dependencies

**Rule:**  
To successfully install a component, first ensure **Runtime** is installed (if not already present in the starting stock). Subsequent components depend on earlier ones in a hierarchical order. For example:  
- **Export** requires **PDF**, which requires **Layout**, which requires **Text**, **Font**, and **Glyph** (all requiring **Runtime**).  
- **Preview** requires **Screen**, which requires **Text**, **Font**, **Glyph**, and **Runtime**.  
- **Print** requires **Raster** and **Glyph** (both requiring **Runtime**).  
- **Raster** and **Screen** require **Glyph** and **Runtime**.  
- **Layout** requires **Text**, **Font**, **Glyph**, and **Runtime**.  

**Applicability:**  
- Always install **Runtime** first if not already present.  
- Install prerequisites in sequence (e.g., **Glyph** → **Font** → **Text** → **Layout** → **PDF** → **Export**).  
- For **Preview**, ensure **Screen** is installed after **Text**, **Font**, and **Glyph**.  

**Unresolved Cases:**  
- Some components (e.g., **Glyph**, **Font**, **Text**) may only require **Runtime** directly, but their installation order might still affect higher-level dependencies.  
- The exact dependency chain for **PDF** or **Layout** is inferred from successful trajectories but not explicitly documented in tool descriptions.  

**Action Strategy:**  
1. Use `inspect` to verify existing outputs and prerequisites.  
2. Install **Runtime** (if missing).  
3. Sequentially install required prerequisites (e.g., **Glyph**, **Font**, **Text**) before higher-level components (e.g., **Layout**, **PDF**, **Export**).  
4. Submit once all required outputs are ready.  

**Counterexample Check:**  
- Failing to install **Layout** before **PDF** (as in CU01-R10) or **Screen** before **Preview** (as in CU01-R12) results in `missing_processing_prerequisite`.  

**Preserved Alternatives:**  
- If **Runtime** is already present, skip its installation.  
- Independent components (e.g., **Raster**) can be installed after **Glyph** and **Runtime** without affecting other dependencies.