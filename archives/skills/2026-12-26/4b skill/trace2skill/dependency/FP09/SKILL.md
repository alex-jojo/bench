---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


- **Verify required output existence**: Check if the required output is explicitly produced by any tool (via `produces` field) before submission.
- **Confirm artifact composition**: Investigate if required outputs require specific combinations of existing artifacts when not directly produced by tools.
- **Avoid premature submission**: Do not submit until all required outputs are explicitly confirmed in the confirmed inventory.


- **Check tool production lists**: Always verify the `produces` field of all tools to ensure required outputs are explicitly generated.
- **Inspect confirmed inventory**: Use the `inspect` tool to confirm all required artifacts are present before publishing.
- **Execute critical steps**: Always call 'cut_openings' after 'extrude_walls' to generate 'walls_with_openings'. Verify 'walls_with_openings' in available_outputs before using 'publish'.


- **Track dependencies**: 'cut_openings' requires 'wall_solids' from 'extrude_walls'. Validate all required artifacts exist in inventory before publishing.
- **Avoid repeats**: Check episode_completed_operations to avoid repeating completed processing.
- **Explicit processing**: Always call explicit processing operations for required outputs. Verify inventory completeness before submission.


- **Verify outputs before publication**: Always verify required outputs in available_outputs before publication. Explicitly execute tools that produce target outputs even if they seem unrelated.
- **Validate step-by-step**: Check available_outputs after each processing step to confirm artifact availability.


## Verification Patterns

Use this section for detailed verification strategies when outputs are missing from available_outputs.