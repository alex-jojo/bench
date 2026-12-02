

**Skill: Sequential Processing with Prerequisite Checks**  
**Rules and Applicability:**  
1. **Inspect First**: Begin with `inspect` to confirm available outputs and prerequisites. This step identifies existing resources and required workflows.  
   - *Example*: In R01, `inspect` revealed no prior outputs, prompting `treat_core`.  

2. **Order-Dependent Processing**: Execute tools in sequence, reusing existing outputs where possible. Each tool’s output is a prerequisite for subsequent steps.  
   - *Example*: R05 required `treat_core` → `form_core` → `shape_joint` → `assemble_unit` to achieve the target.  

3. **Submit on Completion**: Use `finish_work_order` or `deliver` once all required outputs are produced.  
   - *Example*: R02 submitted after `form_core` was completed.  

4. **Handle Starting Stock**: If starting stock includes preprocessed outputs (e.g., `activated_joint` in R04), skip redundant steps.  
   - *Example*: R04 used `activated_joint` to directly proceed to `shape_joint`.  

5. **Failure on Missing Prerequisites**: If a tool’s input is missing, the order fails (e.g., R11 failed due to missing `form_core`).  

**Unresolved Cases**:  
- **Independent Operations**: If tools are independent (e.g., `calibrate_bench` and `tune_unit`), they may be reordered if no dependencies exist.  
- **Product Acceptance**: For complex targets like `product-vela` (R19), ensure all intermediate outputs are produced before submission, even if some steps are redundant.  

**Observations**:  
- Successful trajectories (R01–R07, R08–R10) follow the inspect → process → submit pattern.  
- Failed trajectories (R11–R19) often result from missing prerequisites or incorrect step ordering.  

**Skill Output**:  
This skill ensures minimal calls by leveraging existing resources, adhering to prerequisite dependencies, and submitting only when all required outputs are achieved. It resolves conflicts by prioritizing sequential processing and reusing available outputs.