

### Reusable Skill: Processing Dependency and Acceptance Rule Inference

**Rule 1: Direct Output Production**  
For local targets (e.g., `output:treat_core`, `output:form_core`), execute the corresponding tool directly if the starting stock contains no prerequisites.  
- *Example*: In **R01**, `output:treat_core` is produced by running `treat_core` immediately.  
- *Counterexample*: In **R11**, attempting `form_core` without prior `treat_core` fails due to missing prerequisites (see `terminal_cause: "missing_processing_prerequisite"`).

**Rule 2: Product Acceptance Chains**  
For product targets (e.g., `product-luma`, `product-vela`), perform a fixed sequence of processing steps required by the acceptance rule.  
- *Example*: **R05** (`product-luma`) requires `form_core` → `assemble_unit` → `finish_work_order`.  
- *Example*: **R06** (`product-vela`) requires `shape_joint` → `calibrate_bench` → `finish_work_order`.  
- *Unresolved Alternative*: The exact chain depends on the product type; no universal rule applies across all products.

**Rule 3: Delivery Workflow**  
For delivery targets (`delivered`), execute a multi-step sequence:  
1. `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`.  
- *Example*: **R08** and **R09** follow this sequence successfully.  
- *Counterexample*: **R20** fails at `deliver` due to incomplete prerequisites (e.g., missing `assemble_unit`).

**Rule 4: Prerequisite Validation**  
Before executing a tool, use `inspect` to confirm available outputs and completed operations.  
- *Example*: In **R02**, `inspect` verifies `treat_core` is already present before running `form_core`.  
- *Counterexample*: In **R13**, skipping `inspect` leads to invalid `assemble_unit` execution (see `terminal_cause: "missing_processing_prerequisite"`).

**Rule 5: Submission Tool Selection**  
Use `finish_work_order` for local/product targets and `deliver` for delivery targets.  
- *Example*: **R01** uses `finish_work_order` for `output:treat_core`.  
- *Example*: **R08** uses `deliver` for `delivered`.  

**Unresolved Cases**  
- The exact processing chain for product types (e.g., `product-luma` vs. `product-vela`) is not universally specified; it depends on hidden acceptance rules.  
- Some failures (e.g., **R18**, **R19**) involve publication rejection, implying additional unobserved validation criteria beyond tool execution.  

**Preserved Operations**  
- Independent tools (e.g., `inspect`, `form_core`, `assemble_unit`) can be reordered if prerequisites are met.  
- Reusing existing outputs (e.g., `treat_core` in **R02**) avoids redundant processing.  

**Conclusion**  
To succeed, identify the target’s required outputs, validate prerequisites via `inspect`, execute the correct sequence of tools, and use the appropriate submission method. Failures often stem from missing prerequisites or incomplete product acceptance chains.