---
name: dependency-w04-r10
description: |
  Sequential execution of core preparation, joint activation, and assembly for product delivery
---

### Sequential Processing for Product Delivery  
**Purpose**  
Execute core preparation, joint activation, and assembly steps required for product delivery workflows.  

**When to Use**  
- When `treat_core`, `form_core`, `shape_joint`, and `activate_joint` are prerequisites for assembly.  
- When starting stock includes raw core material and calibration tools.  

**Inputs / Expected Context**  
- Starting stock with raw core material and `calibrate_bench`.  
- No pre-existing `output:treat_core` or `output:form_core`.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: core material available | provides: treated and formed core]  
2. Execute `shape_joint` to produce `output:shape_joint`.  
3. Execute `activate_joint` to produce `output:activate_joint`.  
4. Execute `assemble_unit` using shaped and activated joints.  
5. Execute `package_unit` to finalize the product.  
6. Confirm all outputs (`assemble_unit`, `package_unit`, `calibrate_bench`, `form_core`, `tune_unit`) are available via `inspect`.  
7. Submit for delivery using `deliver`.  

**Verification**  
- `inspect` confirms `output:form_core` (via shared sequence), `output:shape_joint`, `output:activate_joint`, and `assemble_unit` are present.  
- `episode_completed_operations` lists all required steps.  

**Constraints / Guardrails**  
- Core preparation must occur before joint operations.  
- Skipping `package_unit` prevents delivery submission.  
- Work unit constraints (starting at 24, ending at 20) remain unchanged.  

**Output**  
- `output:package_unit` as the final product, ready for delivery.
