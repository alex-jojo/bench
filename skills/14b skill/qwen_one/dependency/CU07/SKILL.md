

### Reusable Skill: Installation Dependency Resolution

**Rule:**  
To install a component, ensure all prerequisite components are installed in a specific order. The dependency chain is:  
`Runtime → Glyph → Font → Text → Layout → [Raster/Screen] → [PDF/Preview/Print/Export]`.  

**Applicability:**  
- **Runtime** is mandatory for all components.  
- **Glyph** is required for **Font**, **Text**, **Layout**, **Raster**, and **Screen**.  
- **Font** is required for **Text**, **Layout**, **Raster**, and **Screen**.  
- **Text** is required for **Layout**, **Raster**, and **Screen**.  
- **Layout** is required for **Raster**, **Screen**, and **PDF**.  
- **Raster** is required for **PDF**, **Print**, and **Export**.  
- **Screen** is required for **Preview**.  
- **PDF** is required for **Export**.  

**Unresolved Alternatives:**  
- Some components (e.g., **Screen**) may have optional dependencies (e.g., **Raster** is not required for **Screen** in some cases, but was installed in successful workflows).  
- **Layout** may not be strictly required for **Screen** in all scenarios, but was installed in successful cases.  

**Observations:**  
- Installing a component without its prerequisites (e.g., **Export** without **PDF**, **Preview** without **Screen**) causes failure.  
- Successful workflows follow a sequential chain from **Runtime** to the target component, ensuring all intermediate steps are completed.  

**Action Plan:**  
1. Install **Runtime** if not already present.  
2. Install **Glyph**, **Font**, **Text**, and **Layout** in sequence.  
3. Branch based on the target component:  
   - For **PDF/Export/Print**: Install **Raster** after **Layout**.  
   - For **Preview/Screen**: Install **Screen** after **Layout**.  
4. Install the target component (e.g., **Export**, **Preview**) only after all prerequisites are met.  
5. Submit once the required output is ready.  

**Counterexamples:**  
- **CU07-R02**: Failed to install **Export** without installing **Raster** and **PDF**.  
- **CU07-R12**: Failed to install **Preview** without **Screen**.  

**Conclusion:**  
Install components in a strict dependency order, starting from **Runtime** and progressing through required intermediates. Avoid installing components out of sequence to prevent voiding the image.