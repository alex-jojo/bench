---
name: dependency-w12-r12
description: |
  Execute shaped joint output by reusing direct tool execution with prerequisite verification
---

### Provisional Skill: Shaped Joint Output Requirements  
**Purpose**  
Produce `output:shape_joint` by reusing the direct tool execution skill after verifying prerequisites through inspection.  

**When to Use**  
- When `output:shape_joint` is required as a terminal operation.  
- When prerequisites are confirmed via `inspect` before execution.  

**Inputs / Expected Context**  
- Starting stock must include `output:form_core` (from `form_core`) and `output:treat_core` (from starting stock).  
- All tool-specific prerequisites must be verified via `inspect`.  

**Workflow**  
1. **Inspect** the workpiece to confirm `output:form_core` and `output:treat_core` are available.  
2. [reuse skill: direct-tool-execution | when: shape_joint required | provides: direct tool output]  
3. **Inspect again** to verify `output:shape_joint` is now available.  
4. **Submit** using `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Verification**  
- Confirm `output:shape_joint` appears in `available_outputs` via `inspect`.  
- Ensure no hidden prerequisites were missed by inspecting before execution.  

**Constraints / Guardrails**  
- Only applicable when all tool-specific prerequisites are explicitly verified.  
- Cannot bypass inspection steps; failure to verify prerequisites voids the operation.  
- Requires `output:form_core` and `output:treat_core` from starting stock.  

**Output**  
- `output:shape_joint` produced via direct tool execution.
