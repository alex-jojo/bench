

### Skill: Installation Dependency Chain for Component Readiness

**Supported Rules**  
1. **Dependency Order**: Components must be installed in a predefined sequence:  
   - **Runtime** → **Glyph** → **Font** → **Layout** → **Text** → **PDF** → **Target Component** (e.g., Export, Screen, etc.).  
   - This order ensures all prerequisites are met before installing the target component.  

2. **Reuse Existing Components**: If a prerequisite (e.g., `runtime_ready`) is already present in `starting_stock`, skip its installation.  

3. **Validation Check**: Before installing a component, verify that all its dependencies are already installed. Missing dependencies cause installation failures (e.g., `missing_processing_prerequisite`).  

4. **Submission Condition**: Submit only when the **required_output** is ready and all dependencies are satisfied.  

**Unresolved Cases**  
- **Variability in Dependencies**: Some components (e.g., **Screen**) require additional steps (e.g., **Raster**) not covered in the core chain.  
- **Optional Components**: Cases like **Preview** or **Print** may require extra dependencies (e.g., **Raster**, **Layout**) not explicitly outlined in the core sequence.  

**Applicability**  
- **Success**: Trajectories like `CU12-R01` (Export) and `CU12-R03` (Font) follow the dependency chain successfully.  
- **Failure**: Trajectories like `CU12-R02` (Export) fail due to missing dependencies (e.g., **Font**).  

**Example Workflow**  
1. Install `runtime_ready`.  
2. Install `glyph_ready`.  
3. Install `font_ready`.  
4. Install `layout_ready`.  
5. Install `text_ready`.  
6. Install `pdf_ready`.  
7. Install `export_ready` (or other target component).  
8. Submit.  

**Note**: Adjust the chain based on the specific target component's dependencies (e.g., **Screen** requires **Raster**). Always inspect available outputs before proceeding.