

**Skill: Sequential Processing for Product Assembly**  
**Rules:**  
1. **Dependency Chain**: Process required outputs in a fixed sequence:  
   - **Core Processing**: `treat_core` → `form_core` (required for joint and assembly steps).  
   - **Joint Processing**: `activate_joint` → `shape_joint` (dependent on core outputs).  
   - **Assembly**: `assemble_unit` (requires joint and core outputs).  
   - **Packaging**: `package_unit` (optional for product delivery).  

2. **Starting Stock**: Reuse pre-existing outputs (e.g., `calibrate_bench`, `treat_core`) as prerequisites.  

3. **Submission**: Use `finish_work_order` for local/product targets or `deliver` for delivery orders once all required outputs are achieved.  

4. **Inspection**: Verify progress via `inspect` to ensure all steps are completed and prerequisites are met.  

**Unresolved Cases**:  
- **Product-Specific Sequences**: Cases like `product-solis` (R04) may require skipping core steps, but no clear pattern exists.  
- **Dependency Conflicts**: Trajectories like R11 failed due to missing prerequisites (e.g., `tune_unit` before `form_core`).  

**Applicability**:  
- Apply to all work orders requiring sequential processing of core, joint, and assembly outputs.  
- Use `inspect` to validate intermediate steps before submission.  
- For product delivery, ensure all assembly and packaging steps are completed.  

**Example**:  
For `product-luma` (R05):  
- `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `package_unit` → `deliver`.  

**Note**: Always confirm acceptance rules for product targets (e.g., `product-solis` may require fewer steps).