---
name: CO-co04-h18
description: |
  The observations establish that when a file path includes the directory component `v2`, the team is `@example/sdk-tooling`. This is derived from the example where the path `sdk/src/orders/v2/custom/models/dispatch.ts` satisfied condition `d` (a directory component is `v2`), leading to the correct label being `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect, ruling out that possibility for this case. However, this does not establish a universal rule, as other paths with `v2` could still belong to different teams. The presence of `v2` is a strong indicator but not definitive without further context.
---

The observations establish that when a file path includes the directory component `v2`, the team is `@example/sdk-tooling`. This is derived from the example where the path `sdk/src/orders/v2/custom/models/dispatch.ts` satisfied condition `d` (a directory component is `v2`), leading to the correct label being `@example/sdk-tooling`. The submitted label `@example/quality` was incorrect, ruling out that possibility for this case. However, this does not establish a universal rule, as other paths with `v2` could still belong to different teams. The presence of `v2` is a strong indicator but not definitive without further context. 

**Instance-Specific Guidance**:  
- **Rule `d` (v2 directory)**: Assign to `@example/sdk-tooling`.  
- **Unresolved Alternative**: Paths with `v2` might occasionally belong to other teams if additional context (e.g., nested directories or file types) is considered.  
- **Trajectory ID**: H18 confirms `v2` maps to `@example/sdk-tooling`.  

**Skill**:  
When a file path contains the directory component `v2`, the team is `@example/sdk-tooling`. This is supported by trajectory H18, but further examples are needed to confirm consistency.
