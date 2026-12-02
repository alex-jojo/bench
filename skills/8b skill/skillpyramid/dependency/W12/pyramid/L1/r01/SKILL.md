---
name: dependency-w12-r01
description: |
  Produce treated core output using direct tool execution via reusable skill
---

### Direct Treated Core Production  
**Purpose**  
Generate `output:treat_core` by leveraging the reusable `direct-tool-execution` skill to invoke the `treat_core` tool directly from starting stock.  

**When to Use**  
- When the target output is `output:treat_core` with no additional dependencies.  
- When `treat_core` can be executed directly from starting stock using the reusable tool execution pattern.  

**Inputs / Expected Context**  
- Starting stock must include the tool’s required inputs (if any).  
- The `treat_core` tool must be executable directly without intermediate steps.  

**Workflow**  
1. **Inspect** the workpiece to confirm starting stock state.  
2. [reuse skill: direct-tool-execution | when: treat_core | provides: output:treat_core]  
3. **Inspect again** to verify the output is available.  
4. **Submit** using `finish_work_order` for local targets.  

**Verification**  
- Confirm `output:treat_core` is present via `inspect`.  
- Ensure no prerequisites (e.g., calibration, assembly) were required.  

**Constraints / Guardrails**  
- Only applicable for `treat_core` with no hidden prerequisites.  
- Starting stock must satisfy all `treat_core` input requirements.  
- Relies on `direct-tool-execution` skill’s constraints for tool execution validity.  

**Output**  
- `output:treat_core` produced directly from starting stock via reusable tool execution.
