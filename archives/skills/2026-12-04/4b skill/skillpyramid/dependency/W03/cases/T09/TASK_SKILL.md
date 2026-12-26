# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A reusable abstraction for composing products through sequential execution of core preparation, joint processing, unit assembly, and final packaging steps.

## Possible Strategies
Follow the product-creation-pattern workflow, performing core formation, joint shaping, assembly, and packaging in sequence to meet delivery requirements.

## Retrieved Lessons
- **product-creation-pattern**: Core processing (form_core) → joint shaping (shape_joint) → unit assembly (assemble_unit) → packaging (package_unit) → delivery (deliver).
- **dependency-w03-r03**: Direct use of activate_joint to produce activate_joint output when no prior steps are needed.
- **dependency-w03-r02**: form_core is required to produce form_core output when treat_core is not available in starting stock.
- **dependency-w03-r05**: Sequence of treat_core → form_core → activate_joint → shape_joint → assemble_unit is sufficient for product-luma production.

## Execution Checklist
1. **Form the Core**: Execute `form_core` to produce `output:form_core` (required for core preparation).
2. **Activate the Joint**: Execute `activate_joint` to produce `output:activate_joint` (required for joint processing).
3. **Shape the Joint**: Execute `shape_joint` to produce `output:shape_joint` (required for joint shaping).
4. **Assemble the Unit**: Execute `assemble_unit` to produce `output:assemble_unit` (required for unit assembly).
5. **Package the Product**: Execute `package_unit` to produce `output:package_unit` (required for final packaging).
6. **Submit for Delivery**: Use `deliver` to submit the product for acceptance once all required outputs are present.

## Cautions
- Ensure no redundant operations are performed. Monitor work units and remaining calls to avoid resource exhaustion.
- Missing prerequisites (e.g., untreated core, unshaped joint) prevent progress and trigger terminal failures.
- Acceptance criteria must include all required outputs from the target product's specifications.
- The `deliver` tool must be used only when all required outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `package_unit`) are present.
- If `inspect` reveals missing outputs, the workpiece is scrapped, and the order ends.