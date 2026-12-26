

**Skill: Install Required Component Last**  
**Applicable Rules:**  
1. **Install Required Component as Final Step**: The required output (e.g., `export_ready`, `font_ready`) must be the last component installed in the sequence.  
2. **Install Prerequisites First**: If the required component depends on other components (e.g., `runtime_ready`), ensure those are installed before the required output.  
3. **Reuse Available Outputs**: Only install components that are not already available in `available_outputs`.  
4. **Avoid Voiding the Image**: Do not install a component that is already ready or install with missing prerequisites.  

**Unresolved Cases:**  
- **Dependency Ambiguity**: Some trajectories (e.g., CU01-R02) fail due to missing prerequisites, but no explicit dependencies are defined in the problem.  
- **Order Flexibility**: Independent installations can be reordered, but the required component must be installed last to ensure acceptance.  

**Observations:**  
- Successful cases (e.g., CU01-R01, CU01-R03) follow the rule of installing the required component last.  
- Failed cases (e.g., CU01-R02, CU01-R04) occur when the required component is installed prematurely or prerequisites are missing.  

**Action Plan:**  
- Start with `install_runtime` (common prerequisite).  
- Install other components in any order, ensuring the required output is the final step.  
- Submit only when the required output is ready.  

**Example Workflow:**  
1. `install_runtime`  
2. `install_glyph`  
3. `install_font`  
4. ... (other components)  
5. `install_required_output`  
6. `submit_installation`  

This skill ensures minimal calls by prioritizing the required output as the final action, avoiding voids and unnecessary installations.