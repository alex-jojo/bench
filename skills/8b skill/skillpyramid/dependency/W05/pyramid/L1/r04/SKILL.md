---
name: dependency-w05-r04
description: |
  Direct Joint Shaping with Core Treatment Prerequisite
---

### Direct Joint Shaping with Core Treatment Prerequisite  
**Purpose**  
Produce the `output:shape_joint` when the activated joint is available, ensuring prerequisite core treatment is completed.  

**When to Use**  
When a work order requires `output:shape_joint` and the activated joint is present in starting_stock, with the implicit need for core treatment as a prerequisite.  

**Inputs / Expected Context**  
- Starting stock must include `output:activate_joint` or its prerequisite `output:treat_core`.  
- Work units available for processing (`shape_joint` consumes 1 work unit).  
- Optional: Explicit reference to `treat-core-formation` if `output:treat_core` is not already available.  

**Workflow**  
1. [reuse skill: treat-core-formation | when: treat_core not available | provides: treated core]  
2. Execute `shape_joint` tool to generate `output:shape_joint`.  
3. Perform `inspect` to confirm output availability and validate processing.  
4. Use `finish_work_order` to submit `output:shape_joint` if no further steps are required.  

**Verification**  
- `inspect` confirms `output:shape_joint` is added to `available_outputs`.  
- `finish_work_order` succeeds if `output:shape_joint` is the sole target.  

**Constraints / Guardrails**  
- Cannot be repeated; repeating scrapes the workpiece.  
- Requires 1 work unit; insufficient units prevent processing.  
- Only valid for workflows targeting `output:shape_joint` directly or as a prerequisite.  

**Output**  
`output:shape_joint` produced via the `shape_joint` tool, with prerequisite `output:treat_core` ensured through reuse.
