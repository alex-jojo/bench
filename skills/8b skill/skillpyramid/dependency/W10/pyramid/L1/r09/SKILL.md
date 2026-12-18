---
name: dependency-w10-r09
description: |
  Sequential Processing for Product Delivery with Direct Tool Execution
---

### Sequential Processing for Product Delivery with Direct Tool Execution

**Purpose**  
Executes a series of tools in sequence to deliver a qualified product, reusing the `execute-tool-directly` skill for direct tool execution when prerequisites are met.

**When to Use**  
When the starting stock includes `output:activate_joint` and `output:treat_core`, and the target requires delivering a product via the `deliver` tool.

**Inputs / Expected Context**  
- Starting stock must contain `output:activate_joint` and `output:treat_core`.  
- The target requires a product delivery, not a local order.  
- All intermediate outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are required for final delivery.  

**Workflow**  
1. [reuse skill: execute-tool-directly | when: form_core | provides: form_core]  
2. [reuse skill: execute-tool-directly | when: shape_joint | provides: shape_joint]  
3. [reuse skill: execute-tool-directly | when: assemble_unit | provides: assemble_unit]  
4. [reuse skill: execute-tool-directly | when: calibrate_bench | provides: calibrate_bench]  
5. [reuse skill: execute-tool-directly | when: tune_unit | provides: tune_unit]  
6. [reuse skill: execute-tool-directly | when: package_unit | provides: package_unit]  
7. **deliver** (submits the product via the `deliver` tool).  

**Verification**  
- Confirm all intermediate outputs (`form_core`, `shape_joint`, etc.) are in `available_outputs`.  
- Validate the `deliver` tool completes successfully, indicating product acceptance.  

**Constraints / Guardrails**  
- Skipping any step in the sequence will fail product acceptance rules.  
- Cannot omit `form_core` even if `treat_core` is pre-present.  
- Only valid when starting stock includes `output:activate_joint` and `output:treat_core`.  

**Output**  
A delivered product meeting the acceptance rule, with all required outputs available.
