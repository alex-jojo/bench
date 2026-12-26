

### Reusable Skill: **Processing Dependency Chain for Target Outputs**

#### **Rules and Applicability**
1. **Direct Output Production**  
   - If the target is a single output (e.g., `output:treat_core`, `output:form_core`), execute the corresponding tool **only if no prerequisites are required**.  
   - Example: In **R01**, `treat_core` was directly called to produce `output:treat_core` with no prior steps needed.

2. **Sequential Prerequisite Fulfillment**  
   - For targets requiring intermediate steps (e.g., `output:assemble_unit`, `product-vela`), process dependencies in a fixed order:  
     `treat_core → form_core → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit`.  
   - Example: **R05** successfully completed all steps in this sequence to produce `output:assemble_unit`.

3. **Inspection for Prerequisite Verification**  
   - Use `inspect` **before** executing a tool to confirm required inputs are available (e.g., `form_core` requires `output:treat_core`).  
   - Example: **R11** failed because `form_core` was called without first verifying `output:treat_core` was present.

4. **Submission Timing**  
   - Submit via `finish_work_order` or `deliver` **only after all required outputs for the target are present** in `available_outputs`.  
   - Example: **R19** failed because `finish_work_order` was called before completing `assemble_unit` and `tune_unit`.

#### **Unresolved Cases**  
- **Ambiguous Acceptance Rules**: Some product targets (e.g., `product-vela`) may have non-explicit dependencies. For example, **R19** failed due to incomplete steps, but the exact required outputs for `product-vela` are not fully clarified in the data.  
- **Alternative Paths**: While the sequence `treat_core → form_core → ...` works, the system may allow reordering of independent operations (e.g., `calibrate_bench` and `tune_unit` in **R07**). However, this requires further validation to avoid missing prerequisites.

#### **Key Observations**  
- **Failure Cause**: Most failures (e.g., R11, R12, R13) stemmed from missing prerequisites, emphasizing the need to verify inputs via `inspect`.  
- **Efficiency**: Optimal workflows (e.g., R01–R04) used **2 calls** (inspect + target tool), while complex product delivery required **6–8 calls** (R08–R10).  

#### **Action Plan**  
1. Map the target to its required output chain using known dependencies.  
2. Use `inspect` to confirm prerequisites are met before executing tools.  
3. Submit only when all required outputs are present in `available_outputs`.  

This skill ensures minimal calls and avoids irreversible failures by respecting processing dependencies.