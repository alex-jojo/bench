

### Reusable Skill: Component Installation Order and Prerequisites

**Rule:**  
Components must be installed in a specific dependency order, starting with `Runtime`, followed by `Glyph`, `Font`, `Layout`, `PDF`, and `Export`. Other components (e.g., `Preview`, `Screen`, `Print`, `Raster`, `Text`) may have similar prerequisite chains. Installing a component without its required prerequisites (e.g., `Export` without `PDF` or `Layout`) results in irreversible failure.

**Applicability:**  
- **Runtime** is a universal prerequisite for most components.  
- **Glyph → Font → Layout → PDF → Export** forms a sequential dependency chain.  
- Components like **Preview** require **Screen**, and **Print** requires **Raster** and **Text**.  
- Always inspect the current state to confirm prerequisites are met before installing a new component.

**Unresolved Cases:**  
- Some components (e.g., `Screen`, `Raster`) have ambiguous prerequisite relationships (e.g., `Screen` may depend on `Layout` or `PDF` in different contexts).  
- The exact dependencies for `Text` and `Print` are not fully clarified in the trajectories.  

**Action Plan:**  
1. Start with `install_runtime` if not already present.  
2. Proceed sequentially through `Glyph`, `Font`, `Layout`, and `PDF` to unlock higher-level components like `Export`.  
3. Use `inspect` to verify available outputs before attempting installations.  
4. Avoid installing components out of order (e.g., `Export` before `PDF`).  

**Example:**  
For `Export`, ensure `Runtime`, `Glyph`, `Font`, `Layout`, and `PDF` are installed first. For `Preview`, ensure `Screen` is installed, which may require `Layout` or `PDF`.  

**Counterexamples:**  
- Attempting `install_export` without `PDF` (e.g., CU11-R02) → failure.  
- Installing `install_print` without `Raster` or `Text` (e.g., CU11-R14) → failure.  

**Key Insight:**  
Each component’s installation is irreversible and voids the image if prerequisites are unmet. Prioritize sequential dependency chains and inspect the current state to avoid failures.