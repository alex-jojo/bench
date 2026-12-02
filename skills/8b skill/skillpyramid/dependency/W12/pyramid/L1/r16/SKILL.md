---
name: dependency-w12-r16
description: |
  Produce package_unit output using direct-tool-execution for terminal packaging operation
---

### Packaging-Unit Output via Direct Execution  
**Purpose**  
Produce `output:package_unit` by directly invoking the packaging station through the reusable `direct-tool-execution` pattern, bypassing intermediate steps.  

**When to Use**  
- When the `package_unit` operation can be executed directly from starting stock.  
- When the workpiece contains all required inputs for `package_unit` without needing prior assembly.  

**Inputs / Expected Context**  
- Starting stock must include the tool’s required inputs (if any).  
- The `package_unit` tool must be available for direct execution via `direct-tool-execution`.  

**Workflow**  
1. **Inspect** the workpiece to confirm starting stock state.  
2. [reuse skill: direct-tool-execution | when: package_unit | provides: direct execution]  
3. **Inspect again** to verify `output:package_unit` is available.  
4. **Submit** using `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Verification**  
- Confirm `output:package_unit` is present via `inspect`.  
- Ensure no prerequisites like `assemble_unit` were required.  

**Constraints / Guardrails**  
- Only applicable for direct execution of `package_unit` without intermediate steps.  
- Starting stock must satisfy all tool-specific input requirements.  
- Cannot be used if the tool requires hidden prerequisites (e.g., calibration).  

**Output**  
- `output:package_unit` produced via direct tool execution.
