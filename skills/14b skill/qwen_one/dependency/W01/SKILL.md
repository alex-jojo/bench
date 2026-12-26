

### Reusable Skill: Processing Dependency and Product Acceptance Logic

**Rule 1: Direct Output Production**  
- **When**: The target is a single output (e.g., `output:treat_core`, `output:form_core`).  
- **Action**:  
  1. **Inspect** to confirm starting stock and available outputs.  
  2. **Directly execute the required processing tool** (e.g., `treat_core`, `form_core`).  
  3. **Inspect again** to verify the output is available.  
  4. **Submit** using `finish_work_order`.  

**Rule 2: Product Acceptance (e.g., `product-luma`, `product-nova`)**  
- **When**: The target is a product requiring multiple interdependent outputs.  
- **Action**:  
  1. **Inspect** to identify missing prerequisites (e.g., `treat_core`, `activate_joint`).  
  2. **Execute processing steps in sequence**:  
     - Core treatment/forming (`treat_core`/`form_core`).  
     - Joint activation/shaping (`activate_joint`/`shape_joint`).  
     - Assembly (`assemble_unit`).  
     - Calibration (`calibrate_bench`).  
     - Tuning (`tune_unit`).  
     - Packaging (`package_unit`).  
  3. **Inspect** to confirm all required outputs are present.  
  4. **Submit** using `finish_work_order` or `deliver` (depending on order type).  

**Rule 3: Prerequisite Validation**  
- **Critical**: Missing prerequisites (e.g., attempting `form_core` without `treat_core`) causes irreversible failure. Always **inspect** before executing a tool to confirm inputs are available.  

**Unresolved Cases**:  
- **Product-specific acceptance rules**: Some products (e.g., `product-nova`) may require unique combinations of outputs not explicitly observed (e.g., `tune_unit` in R07 vs. R05).  
- **Order of operations**: While most successful cases followed a logical sequence, some trajectories (e.g., R09) required additional steps like `calibrate_bench` before `assemble_unit`.  

**Counterexample Check**:  
- **Failed Trajectory R11**: Attempted `form_core` without `treat_core` in starting stock → failure.  
- **Successful Trajectory R05**: All prerequisites (e.g., `treat_core`, `activate_joint`) were met before `assemble_unit`.  

**Summary**: Always validate prerequisites via `inspect`, execute required processing steps in a logical sequence, and submit only when all outputs are confirmed. Product acceptance may require additional steps beyond direct output production.