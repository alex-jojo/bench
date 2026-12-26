

### Reusable Skill: Component Installation Dependencies

**Rule:**  
Each component installation requires specific prerequisites to be installed first. The base requirement is **`Runtime`**, which must be installed before any other component. Subsequent components have hierarchical dependencies:  
- **`Glyph`** is required for **`Font`**, **`Raster`**, **`Screen`**, and **`Text`**.  
- **`Font`** and **`Text`** are prerequisites for **`Layout`**.  
- **`Layout`** is required for **`PDF`**.  
- **`PDF`** is required for **`Export`**.  
- **`Raster`** is required for **`Print`**.  
- **`Screen`** is required for **`Preview`**.  

**Applicability:**  
1. Always install **`Runtime`** first if not already present.  
2. Install **`Glyph`** next, as it is foundational for multiple components.  
3. Proceed sequentially through dependencies (e.g., `Font` → `Text` → `Layout` → `PDF` → `Export`).  
4. For **`Preview`**, ensure **`Screen`** is installed. For **`Print`**, ensure **`Raster`** is installed.  

**Unresolved Cases:**  
- Some trajectories (e.g., `CU01-R06`, `CU01-R16`) show failures when installing components like `PDF` or `Preview` despite seemingly meeting prerequisites. This suggests potential hidden dependencies or conflicts not explicitly documented in the provided data. Further analysis of such cases is needed to refine the rules.  

**Action Plan:**  
- Use `inspect` to verify available outputs and confirm prerequisites before installing a component.  
- Submit only when the **required_output** (e.g., `export_ready`, `preview_ready`) is confirmed in `available_outputs`.  
- Avoid installing components with missing prerequisites to prevent voiding the image.  

This skill ensures minimal calls and adherence to dependencies, aligning with the goal of completing work orders efficiently.