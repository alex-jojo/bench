---
name: dependency-w12-r09
description: |
  Sequential Processing for Product Delivery with Direct Tool Execution
---

### Sequential Processing for Product Delivery with Direct Tool Execution  
**Purpose**  
Execute a sequence of tools for product delivery, leveraging direct tool execution for terminal operations.  

**When to Use**  
- When starting stock includes `output:activate_joint` and `output:treat_core`.  
- For product delivery requiring sequential execution of core formation, assembly, joint shaping, calibration, tuning, packaging, and delivery.  

**Inputs / Expected Context**  
- Starting stock with `output:activate_joint` and `output:treat_core`.  
- Tools `form_core`, `assemble_unit`, `shape_joint`, `calibrate_bench`, `tune_unit`, `package_unit`, and `deliver`.  

**Workflow**  
1. **[reuse skill: direct-tool-execution | when: form_core | provides: output:form_core]**  
2. **[reuse skill: direct-tool-execution | when: activate_joint | provides: output:activate_joint]**  
3. **[reuse skill: direct-tool-execution | when: treat_core | provides: output:treat_core]**  
4. **[reuse skill: direct-tool-execution | when: shape_joint | provides: output:shape_joint]**  
5. **[reuse skill: direct-tool-execution | when: calibrate_bench | provides: output:calibrate_bench]**  
6. **Execute `assemble_unit` using `output:form_core`, `output:activate_joint`, and `output:treat_core`**  
7. **Execute `tune_unit` using `output:assemble_unit`, `output:shape_joint`, and `output:calibrate_bench`**  
8. **Execute `package_unit` using all prior outputs**  
9. **Submit via `deliver` when `output:package_unit` is available**  

**Verification**  
- Confirm all direct tool outputs are present via `inspect`.  
- Ensure sequential dependencies are satisfied (e.g., `form_core` before `assemble_unit`).  

**Constraints / Guardrails**  
- Direct tool execution is only valid for terminal operations with no prerequisites.  
- Reordering steps (e.g., `calibrate_bench` before `form_core`) may fail due to missing prerequisites.  
- `inspect` is optional but recommended for validation.  

**Output**  
- Final product via `output:package_unit` for delivery acceptance.
