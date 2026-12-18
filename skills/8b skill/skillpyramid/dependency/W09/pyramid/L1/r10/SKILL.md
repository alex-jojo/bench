---
name: dependency-w09-r10
description: |
  Sequential Processing for Product Delivery with Direct Tool Execution
---

### Sequential Processing for Product Delivery with Direct Tool Execution  
**Purpose**  
Execute a sequence of processing steps to deliver a product, leveraging direct tool execution for atomic operations when prerequisites are met.  

**When to Use**  
- When a product delivery requires sequential processing of core preparation, calibration, assembly, tuning, and packaging.  
- When direct tool execution (e.g., `treat_core`, `activate_joint`) is valid due to confirmed prerequisites.  

**Inputs / Expected Context**  
- Starting stock with `output:activate_joint` and `output:shape_joint`.  
- A workpiece requiring `treat_core` → `form_core` sequence, `calibrate_bench` before `assemble_unit`, and `package_unit` before `deliver`.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: treat_core prerequisites are met | provides: treated core]  
2. [reuse skill: direct-tool-execution | when: form_core prerequisites are met | provides: formed core]  
3. [reuse skill: direct-tool-execution | when: calibrate_bench prerequisites are met | provides: calibrated fixture]  
4. [reuse skill: direct-tool-execution | when: assemble_unit prerequisites are met | provides: assemble_unit output]  
5. [reuse skill: direct-tool-execution | when: tune_unit prerequisites are met | provides: tuning-station output]  
6. [reuse skill: direct-tool-execution | when: package_unit prerequisites are met | provides: packaging-station output]  
7. Submit via `deliver` to complete the product delivery.  

**Verification**  
- Confirm `output:treat_core`, `output:form_core`, `output:calibrate_bench`, `output:assemble_unit`, `output:tune_unit`, and `output:package_unit` are available via inspection after each step.  
- Ensure all required outputs are present before submission.  

**Constraints / Guardrails**  
- Requires starting stock with `output:activate_joint` and `output:shape_joint`.  
- `package_unit` is mandatory for delivery acceptance.  
- Direct tool execution depends on verified prerequisites via `inspect`.  

**Output**  
- A delivered product meeting all acceptance criteria through sequential processing with atomic tool executions.
