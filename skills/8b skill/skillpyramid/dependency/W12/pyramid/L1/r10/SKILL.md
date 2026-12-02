---
name: dependency-w12-r10
description: |
  Sequential Processing for Product Delivery using direct tool execution
---

### Sequential Processing for Product Delivery  
**Purpose**  
Execute a fixed sequence of direct tool executions to produce a deliverable product, leveraging pre-existing starting stock for dependencies.  

**When to Use**  
- When a product requires a standardized sequence of direct tool executions.  
- When starting stock includes critical pre-processed components (e.g., activated joint).  

**Inputs / Expected Context**  
- Starting stock with pre-processed components (e.g., activated joint).  
- Availability of tools: `treat_core`, `shape_joint`, `calibrate_bench`, `tune_unit`, `form_core`, `assemble_unit`, `package_unit`.  

**Workflow**  
1. **Inspect** the workpiece to confirm starting stock state.  
2. [reuse skill: direct-tool-execution | when: treat_core | provides: treat_core output]  
3. [reuse skill: direct-tool-execution | when: shape_joint | provides: shape_joint output]  
4. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrate_bench output]  
5. [reuse skill: direct-tool-execution | when: tune_unit | provides: tune_unit output]  
6. [reuse skill: direct-tool-execution | when: form_core | provides: form_core output]  
7. [reuse skill: direct-tool-execution | when: assemble_unit | provides: assemble_unit output]  
8. [reuse skill: direct-tool-execution | when: package_unit | provides: package_unit output]  
9. **Deliver** the final product using `deliver` to satisfy acceptance rules.  

**Verification**  
- Confirm all tool outputs are available via `inspect` after each step.  
- Validate `deliver` succeeds only after all prior steps complete.  

**Constraints / Guardrails**  
- Requires starting stock to include critical pre-processed components.  
- Cannot parallelize steps; sequence must follow tool dependencies.  
- Only applicable when tools have no hidden prerequisites (e.g., `treat_core` does not require calibration).  

**Output**  
- A fully assembled and packaged product ready for delivery.
