

### Reusable Skill: Processing Dependencies and Product Acceptance Rules

**Rules for Processing Outputs**  
- **Core Outputs**:  
  - `treat_core` and `form_core` are standalone operations. They require no prerequisites beyond the starting stock (e.g., `treat_core` in R01, `form_core` in R02).  
  - If the starting stock already includes a required input (e.g., `treat_core` present in R02), skip redundant steps.  

- **Joint Outputs**:  
  - `activate_joint` and `shape_joint` are independent. They require no prerequisites beyond the starting stock (e.g., R03, R04).  

- **Assembly and Calibration**:  
  - `assemble_unit` is required for product acceptance (e.g., R05, R06).  
  - `calibrate_bench` is mandatory for product delivery (e.g., R06, R08).  

- **Product Acceptance**:  
  - **Local Targets** (e.g., `output:treat_core`): Complete the specific processing step (e.g., `treat_core`) and submit via `finish_work_order`.  
  - **Product Targets** (e.g., `product-luma`, `product-vela`): Require **all** of:  
    1. Core processing (`form_core` or `treat_core`).  
    2. `assemble_unit`.  
    3. `calibrate_bench`.  
    4. `tune_unit` (if applicable, e.g., R06, R08).  
    5. `package_unit` (for delivery, e.g., R08, R09).  
  - Submit via `deliver` for delivery acceptance or `finish_work_order` for local product targets.  

**Key Constraints**  
- **Prerequisites**: Always verify available outputs using `inspect` before attempting a step (e.g., R11, R12 failed due to missing prerequisites).  
- **Order Independence**: Most steps are independent (e.g., `form_core` and `assemble_unit` can be reordered if prerequisites are met).  
- **Submission**: Only submit when all required outputs are present (e.g., R18–R20 failed due to incomplete outputs).  

**Unresolved Cases**  
- **Product-Specific Rules**: Acceptance rules for `product-luma` vs. `product-vela` are not explicitly defined in the data.  
- **Optional Steps**: Some trajectories (e.g., R06) include `tune_unit` and `calibrate_bench`, but their necessity for all product types is unclear.  

**Example Workflow for Product Delivery**  
1. Use `inspect` to confirm starting stock.  
2. Complete missing core processing (e.g., `form_core`).  
3. Run `assemble_unit`.  
4. Calibrate (`calibrate_bench`).  
5. Tune (`tune_unit`).  
6. Package (`package_unit`).  
7. Submit via `deliver`.  

**Efficiency Tip**: Minimize calls by reusing existing outputs (e.g., skip `treat_core` if already present in R02).