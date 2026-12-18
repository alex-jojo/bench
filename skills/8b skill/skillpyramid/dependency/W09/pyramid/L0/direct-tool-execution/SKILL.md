---
name: direct-tool-execution
description: |
  Execute a tool directly when prerequisites are confirmed via inspection, producing the target output without intermediate steps.
---

### Direct Tool Execution  
**Purpose**  
Perform a tool operation directly when its prerequisites are confirmed via inspection, producing the target output without requiring additional processing.  

**When to Use**  
- When the target output is explicitly required and all prerequisites are already fulfilled (e.g., `treat_core`, `activate_joint`, `shape_joint`, or `form_core`).  
- When no intermediate steps (e.g., calibration, assembly, or shaping) are mandated by the acceptance rule.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` that includes all prerequisites for the target tool.  
- The target output must be explicitly defined in the work order (e.g., `output:treat_core`, `output:activate_joint`).  

**Workflow**  
1. **Inspect** the workpiece to verify all prerequisites for the target tool are met.  
2. **Execute the tool** directly (e.g., `treat_core`, `activate_joint`) to produce the target output.  
3. **Re-inspect** to confirm the output is available.  
4. **Submit** via `finish_work_order` for local targets or `deliver` for product delivery.  

**Verification**  
- Confirm the target output (`output:<tool-name>`) is in `available_outputs` after execution.  
- Ensure no prerequisites are missing, as indicated by inspection reports.  

**Constraints / Guardrails**  
- **Instance-specific**: This rule applies only when prerequisites are explicitly confirmed via inspection.  
- **No Redundancy**: Avoid executing this skill if prerequisites are unverified, as it may fail with `missing_processing_prerequisite`.  
- **Tool-Specific**: The target tool must be explicitly defined (e.g., `treat_core`, `activate_joint`).  

**Output**  
- The target output (`output:<tool-name>`) produced directly by the tool, ready for reuse or submission.

[reuse skill: direct-tool-execution | when: tool prerequisites confirmed | provides: direct tool execution]
