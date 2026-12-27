

**Skill: Sequential Processing with Inspection and Prerequisite Checks**  
**Rules:**  
1. **Inspect First:** Begin by inspecting the workpiece to identify available outputs and required prerequisites.  
2. **Process in Order:** Execute processing steps in the order dictated by the required output and available resources, reusing existing outputs where possible.  
3. **Prerequisite Check:** Ensure all inputs for a processing step are present; missing prerequisites result in failure (e.g., R11, R12).  
4. **Submit When Ready:** Use `finish_work_order` or `deliver` only when all required outputs (e.g., `output:treat_core`, `product-luma`) are achieved via valid processing paths.  

**Applicability:**  
- **R01/R02/R03:** Directly process the target output (e.g., `treat_core`, `form_core`, `activate_joint`) after inspection.  
- **R04/R05/R08/R09/R10:** Combine sequential steps (e.g., `shape_joint`, `treat_core`, `form_core`, `assemble_unit`) when starting stock includes partial outputs.  
- **R06/R07:** Process the target output (`calibrate_bench`, `tune_unit`) directly if prerequisites are met.  

**Unresolved Cases:**  
- **R11/R12/R13/R14/R15/R16/R17/R18/R19/R20:** Failed attempts due to missing prerequisites (e.g., `form_core` requires `treat_core` and `activate_joint`).  
- **R18/R19/R20:** Submission failures (`publication_rejected`) when required outputs were incomplete or invalid.  

**Preserved Alternatives:**  
- **Independent Operations:** Tools like `calibrate_bench` or `tune_unit` may be reordered if they do not depend on other steps.  
- **Resource Constraints:** Work units and calls must be minimized to avoid scrapping (e.g., R01/R02/R03 use 2 calls, while R05/R08 use 6).  

**Counterexamples:**  
- **R11/R12:** Failed to process `form_core` without `treat_core` and `activate_joint`, leading to scrapping.  
- **R18/R19/R20:** Incorrect submission (`publication_rejected`) due to incomplete outputs (e.g., missing `package_unit` in R20).  

**Conclusion:**  
This skill emphasizes inspecting first, adhering to prerequisite dependencies, and minimizing steps to complete the task efficiently. Resolving conflicts requires prioritizing required outputs and avoiding redundant or invalid operations.