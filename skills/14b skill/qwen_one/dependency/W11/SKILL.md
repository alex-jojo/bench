

### Reusable Skill: Processing Dependency and Acceptance Rule Inference

#### **Rules for Processing Dependencies**
1. **Direct Output Production**  
   - If the target is a specific output (e.g., `output:treat_core`, `output:form_core`), execute the corresponding tool **only if the output is not already present** in the starting stock.  
   - Example:  
     - `treat_core` → `form_core` (requires `treat_core`).  
     - `activate_joint` → `shape_joint` (requires `activate_joint`).  

2. **Product/Delivery Acceptance Prerequisites**  
   - For product/delivery targets (e.g., `delivered`, `product-orion`), **all intermediate outputs** must be completed in a specific order:  
     **`treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`.  
   - Missing any step (e.g., skipping `tune_unit` or `package_unit`) results in **publication rejection** or **scrapping** (as seen in R18, R19).  

3. **Prerequisite Validation**  
   - Before executing a tool, ensure all its **implicit prerequisites** are met (e.g., `form_core` requires `treat_core`, `assemble_unit` requires `form_core` and `shape_joint`).  
   - Use `inspect` to verify available outputs and prerequisites (e.g., R11 failed due to missing `treat_core` for `form_core`).  

4. **Submission Rules**  
   - Use `finish_work_order` for **local targets** (e.g., `output:treat_core`).  
   - Use `deliver` for **product/delivery targets** (e.g., `delivered`) **only after all intermediate outputs are completed**.  

---

#### **Unresolved Cases**  
- **Alternative Orders**: While most steps follow a strict sequence (e.g., `form_core` → `assemble_unit`), the data does not confirm if some steps (e.g., `calibrate_bench` and `tune_unit`) can be reordered.  
- **Missing Prerequisite Definitions**: The explicit dependencies for tools like `assemble_unit` or `package_unit` are inferred from failures (e.g., R13, R16). Further data would clarify if these are strict or flexible.  

---

#### **Key Observations**  
- **Efficiency**: Successful workflows (e.g., R01–R07) use **minimal steps** (2–4 calls) by avoiding redundant operations.  
- **Failure Patterns**: Most failures (e.g., R11–R17) result from **missing prerequisites** or **incorrect submission** (e.g., delivering before `package_unit`).  
- **Resource Constraints**: Work units and calls are limited; reusing existing outputs (e.g., `treat_core` in R02) avoids unnecessary processing.  

**Apply**: For new tasks, first check starting stock, validate prerequisites, execute required tools in order, and submit using the correct tool.