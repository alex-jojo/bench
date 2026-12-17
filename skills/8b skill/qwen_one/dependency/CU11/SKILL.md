

### Skill: Install Components in Dependency Order with Prerequisite Checks

**Supported Rules:**  
1. **Base Dependency Chain:**  
   - **Runtime** is a mandatory prerequisite for all components.  
   - **Glyph** is required for **Font**, **Layout**, **PDF**, **Text**, **Print**, **Raster**, and **Screen**.  
   - **Font** is required for **Layout**, **PDF**, **Text**, **Print**, **Raster**, and **Screen**.  
   - **Layout** is required for **PDF**, **Text**, **Print**, **Raster**, and **Screen**.  

2. **Order of Installation:**  
   - Always install **Runtime** first.  
   - Install **Glyph** next, unless already present.  
   - Install **Font** after **Glyph** (if not present).  
   - Install **Layout** after **Font** (if not present).  
   - Install the target component only after its prerequisites are met.  

3. **Prerequisite Validation:**  
   - Skip components already in **starting_stock**.  
   - Fail if a required prerequisite is missing (e.g., installing **Export** without **Font** or **Layout**).  

4. **Submission:**  
   - Submit only after the target component is installed and all prerequisites are confirmed.  

**Unresolved Cases:**  
- **Ambiguity in Dependencies:** Some components (e.g., **Preview**, **Print**) may require additional prerequisites not explicitly tied to the chain (e.g., **Text** or **Raster**).  
- **Optional Components:** Cases like **Screen** or **Preview** may depend on non-linear prerequisites (e.g., **PDF** or **Layout**) not covered in the base chain.  

**Example Workflow:**  
For **Export**:  
1. Install **Runtime** (if not present).  
2. Install **Glyph** (if not present).  
3. Install **Font** (if not present).  
4. Install **Layout** (if not present).  
5. Install **PDF** (if not present).  
6. Install **Export**.  
7. Submit.  

**Failure Avoidance:**  
- If **Runtime** is missing, installation fails (e.g., **CU11-R02**).  
- If **Font** is missing before **Export**, installation fails (e.g., **CU11-R04**).  

This skill ensures minimal calls by reusing existing components and avoiding invalid installations.