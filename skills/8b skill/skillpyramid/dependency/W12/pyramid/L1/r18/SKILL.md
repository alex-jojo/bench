---
name: dependency-w12-r18
description: |
  Provisional Skill: **Product Acceptance Requires Assembly and Packaging with Direct Tool Execution**
---

### Provisional Skill: **Product Acceptance Requires Assembly and Packaging with Direct Tool Execution**

**Purpose**  
Ensure product-orion acceptance by completing assembly and packaging steps using direct tool execution, bypassing intermediate prerequisites.

**When to Use**  
- When submitting a product-orion target requiring assembly and packaging.  
- When the workpiece contains starting stock for direct tool execution (e.g., `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`).  

**Inputs / Expected Context**  
- Starting stock with raw components (e.g., core, joints, fixture).  
- Availability of tools `assemble_unit`, `package_unit`, and prerequisites for direct execution (e.g., `treat_core`, `form_core`).  

**Workflow**  
1. **[reuse skill: direct-tool-execution | when: core treated | provides: output:treat_core]**  
2. **[reuse skill: direct-tool-execution | when: core formed | provides: output:form_core]**  
3. **[reuse skill: direct-tool-execution | when: joint shaped | provides: output:shape_joint]**  
4. **[reuse skill: direct-tool-execution | when: bench calibrated | provides: output:calibrate_bench]**  
5. **Execute** `assemble_unit` to integrate components into the unit.  
6. **Execute** `package_unit` to finalize the product-orion packaging.  
7. **Submit** using `deliver` for product-orion acceptance.  

**Verification**  
- Confirm `assemble_unit` and `package_unit` outputs via `inspect`.  
- Ensure all direct tool executions (steps 1–4) succeeded without prerequisites.  

**Constraints / Guardrails**  
- Requires starting stock for direct tool execution.  
- Cannot bypass `assemble_unit` and `package_unit` for product-orion.  
- Fails if direct tool execution prerequisites are unmet.  

**Output**  
- Fully assembled and packaged product-orion ready for delivery.
