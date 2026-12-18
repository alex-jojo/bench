---
name: dependency-w06-r11
description: |
  Form core by reusing direct-tool-execution for direct output production
---

### Form Core with Direct Tool Execution

**Purpose**  
Produce the formed core output by reusing the direct-tool-execution skill for direct output production when prerequisites are met.

**When to Use**  
- When forming a core and prerequisites are confirmed via external validation.  
- When relying on a standardized direct execution pattern for tool invocation.  

**Inputs / Expected Context**  
- A tool name (`form_core`) and starting_stock containing all required inputs for the tool, including `output:shape_joint`, `output:calibrate_bench`, and any other prerequisites.  
- Access to `inspect` for verifying available outputs.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: prerequisites are met in starting_stock | provides: direct output production]  
2. Confirm output availability via `inspect` or terminal success.  

**Verification**  
- Check `available_outputs` for `output:form_core`.  
- Ensure no missing prerequisites were present in starting_stock.  

**Constraints / Guardrails**  
- Relies on external prerequisite validation via `direct-tool-execution`.  
- Single-use: Repeating the tool after success scraps the workpiece.  
- Cannot be applied if prerequisites are unmet; use `inspect` to resolve missing dependencies.  

**Output**  
- The `output:form_core` produced by the `form_core` tool.
