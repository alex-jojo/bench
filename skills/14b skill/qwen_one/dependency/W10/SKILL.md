

### Reusable Skill: Processing Dependencies and Product Acceptance

**Rule 1: Single-Output Targets**  
- Directly execute the processing tool that produces the required output (e.g., `treat_core` for `output:treat_core`), then submit with `finish_work_order`.  
- **Prerequisite**: No prior steps required unless specified by the tool's input dependencies (e.g., `form_core` requires `output:treat_core`).  

**Rule 2: Product Acceptance**  
- Products (e.g., `product-luma`, `product-vela`) require **multiple outputs** as per their acceptance rules.  
  - **Example**:  
    - `product-luma` requires `output:form_core` and `output:assemble_unit` (as in R05).  
    - `product-vela` requires `output:shape_joint`, `output:assemble_unit`, and `output:calibrate_bench` (as in R06).  
- **Order**: Process prerequisites sequentially (e.g., `form_core` → `assemble_unit` → `calibrate_bench`).  
- **Submission**: Use `finish_work_order` after all required outputs are completed.  

**Rule 3: Prerequisite Checks**  
- **Before executing a tool**, verify that all its **inputs** are present in `available_outputs` (via `inspect`).  
  - **Example**:  
    - `form_core` requires `output:treat_core` (R02 succeeds; R11 fails due to missing `treat_core`).  
    - `shape_joint` requires `output:activate_joint` (R04 succeeds; R12 fails due to missing `activate_joint`).  

**Rule 4: Product Delivery**  
- For delivery (`delivered`), ensure all product-specific outputs are completed, then run `package_unit` and `deliver`.  
  - **Example**: `product-luma` → `form_core` → `assemble_unit` → `package_unit` → `deliver` (R08).  

**Unresolved Cases**:  
- **Product-Specific Rules**: Acceptance rules for products like `product-luma` and `product-vela` are inferred from successful trajectories but may vary.  
- **Tool Inputs**: Some tools (e.g., `tune_unit`, `calibrate_bench`) may have implicit prerequisites not explicitly stated in the tool descriptions.  

**Counterexamples**:  
- **R11**: Failed to run `form_core` due to missing `output:treat_core` (Rule 3).  
- **R12**: Failed to run `shape_joint` due to missing `output:activate_joint` (Rule 3).  
- **R18/R19/R20**: Submission failed (`publication_rejected`) due to incomplete product-specific outputs (Rule 2).  

**Action Plan**:  
1. Use `inspect` to confirm prerequisites for each tool.  
2. Execute processing steps in order of dependencies.  
3. Submit only when all required outputs are present.  

This skill balances efficiency (minimizing calls) and correctness by adhering to observed dependencies and acceptance rules.