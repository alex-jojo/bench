

### Reusable Skill: Sequential Processing with Inspection and Submission

**Supported Rules:**
1. **Initial Inspection**: Begin with `inspect` to identify available outputs and starting stock. This step is critical for determining prerequisites and avoiding redundant operations.
2. **Direct Processing**: If the required output is a single tool's output (e.g., `output:treat_core`), directly process it using the corresponding tool. For example, `treat_core` is processed when the starting stock lacks it.
3. **Prerequisite-Driven Sequencing**: For multi-step outputs (e.g., `product-luma`), follow a fixed sequence of tools based on acceptance rules. Example: `treat_core → form_core → activate_joint → shape_joint → assemble_unit → finish_work_order`.
4. **Final Inspection and Submission**: After completing all required processing steps, inspect again to confirm all outputs are present. Submit using `finish_work_order` (for local orders) or `deliver` (for delivery orders).

**Applicability:**
- **Single-Step Orders**: Directly process the required output (e.g., `treat_core`, `calibrate_bench`) if available in starting stock or via a single tool.
- **Multi-Step Orders**: Follow a predefined sequence of tools (e.g., `treat_core → form_core → assemble_unit`) to meet product acceptance rules. Ensure prerequisites (e.g., `activate_joint` for `shape_joint`) are met before proceeding.
- **Preexisting Inputs**: Leverage starting stock (e.g., `activated joint` in R04) to skip unnecessary steps.

**Unresolved Cases:**
- **Ambiguous Prerequisites**: If a tool's input is not explicitly listed in starting stock or prior steps, the sequence may require trial and error (e.g., R11 failed due to missing `activate_joint` for `form_core`).
- **Product-Specific Rules**: For products like `product-luma`, the exact sequence of tools may vary based on hidden acceptance rules, requiring observation of successful trajectories (e.g., R05’s 5-step sequence).

**Example Workflow:**
1. `inspect` → 2. Process missing outputs (e.g., `treat_core`) → 3. `inspect` → 4. Process next step (e.g., `form_core`) → 5. Repeat until all required outputs are met → 6. `finish_work_order` or `deliver`.

This skill balances efficiency (minimizing calls) and correctness by adhering to observed sequences and leveraging starting stock.