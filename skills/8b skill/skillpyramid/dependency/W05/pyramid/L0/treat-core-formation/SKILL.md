---
name: treat-core-formation
description: |
  Run the core-treatment station to produce the treated core output.
---

### Purpose
Produce the treated core output required by multiple workflows.

### When to Use
When the treat_core tool is needed to generate output:treat_core.

### Inputs / Expected Context
No specific inputs required beyond the availability of the treat_core tool.

### Workflow
[reuse skill: treat-core-formation | when: treat_core tool is needed | provides: treated core output]
1. Run the treat_core tool to produce output:treat_core.

### Verification
Confirm that output:treat_core is available in available_outputs.

### Constraints / Guardrails
- Cannot be repeated; repeating scrapes the workpiece.
- Requires 1 work unit; insufficient units prevent processing.

### Output
output:treat_core produced via the treat_core tool.
