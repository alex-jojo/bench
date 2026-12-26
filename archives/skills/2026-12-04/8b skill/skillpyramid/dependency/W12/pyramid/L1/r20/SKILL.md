---
name: dependency-w12-r20
description: |
  Packaging is a prerequisite for delivery
---

### Provisional Skill: Packaging is a prerequisite for delivery

#### **Purpose**  
Ensure packaging is executed before delivery to meet acceptance criteria.

#### **When to Use**  
- When delivery requires packaging as a mandatory output.  
- After confirming all other required outputs (e.g., `assemble_unit`, `tune_unit`) are available.  

#### **Inputs / Expected Context**  
- Availability of `package_unit` output via direct execution.  
- Completion of all non-packaging operations (e.g., `treat_core`, `form_core`).  

#### **Workflow**  
1. **[reuse skill: direct-tool-execution | when: packaging required | provides: package_unit]**  
   Execute the packaging station to produce `output:package_unit` directly from starting stock.  
2. **Inspect** to confirm `package_unit` is available.  
3. **Submit** using `deliver` for product/delivery orders.  

#### **Verification**  
- Confirm `package_unit` is present via `inspect`.  
- Ensure no prerequisites (e.g., calibration, assembly) were required.  

#### **Constraints / Guardrails**  
- Only applicable for tools with no hidden prerequisites.  
- Cannot be used if the tool requires intermediate steps (e.g., `assemble_unit` before `tune_unit`).  
- Starting stock must satisfy all tool-specific input requirements.  

#### **Output**  
- The tool’s target output (`output:package_unit`).
