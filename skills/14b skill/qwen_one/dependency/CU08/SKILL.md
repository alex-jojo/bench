

### Skill: Component Installation Dependencies and Order

**Rule:**  
To successfully install a target component, first ensure **Runtime** is installed (if not already present in `starting_stock`). Then install **Glyph**, followed by **Font** and **Text**. Subsequent components (e.g., Layout, Raster, PDF, Preview, Print, Screen) depend on prior installations and must be installed in a specific sequence to satisfy prerequisites. Finally, install the **target component** once all prerequisites are met, then submit.

**Applicability:**  
- **Runtime** is a universal prerequisite for all components except itself.  
- **Glyph** is required for Font, Text, Layout, Screen, and other components.  
- **Font** and **Text** are prerequisites for Layout, Raster, PDF, Preview, and Print.  
- **Layout** and **Raster** are prerequisites for PDF, Print, and Preview.  
- **Screen** is required for Preview and Print.  
- **PDF** and **Preview** are prerequisites for **Export** (in some cases).  

**Unresolved Cases:**  
- The exact dependency chain for **Preview** and **Print** may vary (e.g., whether **Screen** is strictly required).  
- Some components (e.g., **Export**) may require all prior components, but this is not explicitly confirmed in all trajectories.  

**Action Plan:**  
1. Use `inspect` to confirm `starting_stock` and identify missing prerequisites.  
2. Install **Runtime** (if missing).  
3. Install **Glyph**, then **Font** and **Text** in any order.  
4. Install **Layout**, **Raster**, and other intermediate components in a sequence that satisfies their dependencies.  
5. Install the **target component** (e.g., Export, PDF, Preview).  
6. Submit once the target is ready.  

**Counterexample Check:**  
- Failing to install **Glyph** before **Font** (e.g., CU08-R02) or skipping **Layout** before **PDF** (e.g., CU08-R10) results in `missing_processing_prerequisite`.  
- Installing **Export** without prior **PDF** or **Raster** (e.g., CU08-R02) voids the image.  

**Preserved Alternatives:**  
- If **Runtime** is already present, skip its installation.  
- Reorder independent steps (e.g., install **Font** and **Text** in any order if both are required).