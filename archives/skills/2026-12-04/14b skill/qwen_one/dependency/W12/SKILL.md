

### Reusable Skill: Processing Dependencies and Product Acceptance

**Rule 1: Direct Output Production**  
For local orders (e.g., `output:treat_core`, `output:form_core`), execute the corresponding tool **once** and submit immediately via `finish_work_order`.  
- *Applicability*: Targets requiring a single output (e.g., R01–R04).  
- *Counterexample*: R11 failed to produce `output:form_core` because `treat_core` was missing (prerequisite for `form_core`).  

**Rule 2: Product-orion Assembly**  
To produce `product-orion`, complete **all** intermediate steps in this sequence:  
1. `form_core` (requires `treat_core` in starting stock).  
2. `assemble_unit` (requires `form_core`).  
3. `activate_joint` (independent).  
4. `shape_joint` (requires `activate_joint`).  
5. `calibrate_bench` (requires `shape_joint`).  
6. `tune_unit` (requires `calibrate_bench`).  
7. `package_unit` (requires `assemble_unit`, `tune_unit`).  
- *Applicability*: Product-orion targets (e.g., R05–R07, R18–R20).  
- *Counterexamples*:  
  - R18 failed due to missing `package_unit`.  
  - R19 failed due to missing `tune_unit` and `package_unit`.  

**Rule 3: Delivery Requirement**  
For delivery (`delivered`), `package_unit` must be completed **before** using `deliver`.  
- *Applicability*: Delivery targets (e.g., R08–R10).  
- *Counterexample*: R20 failed due to missing `package_unit`.  

**Unresolved Cases**  
- **Parallel Operations**: Some steps (e.g., `tune_unit` in R07) may be reordered if prerequisites are met, but this is unconfirmed.  
- **Starting Stock Ambiguity**: If starting stock includes partial outputs (e.g., `activate_joint` in R11), dependencies like `shape_joint` may still fail if other prerequisites (e.g., `treat_core`) are missing.  

**Action Plan**  
1. Use `inspect` to verify available outputs and prerequisites.  
2. Execute tools in dependency order (Rule 2) for product-orion.  
3. Confirm `package_unit` is completed before delivery.  
4. Submit via `finish_work_order` or `deliver` only when all required outputs are present.  

*Note: Always validate prerequisites via `inspect` before attempting a tool to avoid irreversible failures.*