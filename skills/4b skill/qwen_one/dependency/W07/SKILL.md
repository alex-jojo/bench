

**Skill: Sequential Processing with Stock Availability Check**  
**Rules:**  
1. **Inspect Initial State**: Begin by inspecting the starting stock to identify available outputs and prerequisites.  
2. **Direct Submission if Prerequisites Exist**: If the required output is already present in the starting stock, submit directly using the appropriate tool (e.g., `finish_work_order` or `deliver`).  
3. **Process Required Steps in Order**: If the required output is missing, process the necessary tools in sequence, reusing available outputs. For example:  
   - `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` (for product-nova).  
   - `form_core` → `assemble_unit` → `calibrate_bench` (for calibrated fixture).  
4. **Final Submission**: After completing all required steps, inspect again to confirm outputs and submit using the correct tool.  

**Applicability**:  
- **Success Cases**: Trajectories where required outputs are met via stock or sequential processing (e.g., R01, R02, R05, R06, R07).  
- **Failure Cases**: Trajectories where missing prerequisites (e.g., `form_core` before `assemble_unit`) or incorrect submission (e.g., R19) cause rejection.  

**Unresolved Cases**:  
- **Product Qualification**: Some submissions (e.g., R19) fail despite meeting output requirements, suggesting additional unobserved rules (e.g., intermediate quality checks).  
- **Independent Operations**: Tools like `calibrate_bench` or `tune_unit` may be reordered if not dependent on other steps.  

**Example Workflow**:  
- **R05**: Start with no stock → process `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → submit.  
- **R02**: Start with `treat_core` → skip `treat_core`, process `form_core` → submit.  

**Note**: Always verify available outputs via `inspect` before processing to avoid redundant or invalid steps.