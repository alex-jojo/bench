---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order. Verify starting_stock and required outputs before proceeding with processing steps. Always confirm that all artifacts needed for the deliverable are present in the available_outputs before attempting to publish. Execute exact tools that produce required outputs (e.g., build_floor_slabs for floor_slabs). Use inspect after each step to verify available_outputs match the target requirements before publishing. Avoid assuming other operations will generate required outputs. Confirm production of required artifacts through direct tool execution, not indirect steps. Prioritize 'cut_openings' after wall_solids are generated. Check that 'walls_with_openings' is in inventory before executing validation steps. Only perform operations that directly contribute to the target output.
