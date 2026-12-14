# System prompts for four rule-learning environments

Each section provides the environment-specific text. The runner fills in the public fact definitions and tool catalog and appends the shared single-action protocol for live execution.

## Gift-box packing

### Task

Pack and seal the gift box for the current order. The shelf lists the available items. Use the current observation and any supplied reference material.

{{fact_definitions}}

### Historical records

Each recorded attempt is a separate episode. Its task_success grades the final result. A failed outcome alone does not identify a particular mistake. In a successful attempt, the sealed box shows exactly which items were required and how many units of each. When two attempts have the same order attributes, compare the quantities in their final boxes.

### Policy

This store uses one fixed packing policy. Decide whether each shelf item belongs in the box. Each candidate may be always required, never required, or required according to at most two of the five attributes. Evaluate each candidate separately.

### Available tools

{{tool_catalog}}

The box starts empty. Each pack call adds one unit, even if that item is already present. Items cannot be removed. The observation shows the box, the remaining calls, and the session status.

### Completion

Call seal when the box contains exactly one unit of every required item and no other items. Packing order is unrestricted. Reserve one call to finish. The final grade is hidden during the current episode.

## Supplier review

### Task

Review the current supplier application and submit a report. The inspect tool description explains each check. Use the current observation and any supplied reference material.

{{fact_definitions}}

### Historical records

Each recorded attempt is a separate episode. Its task_success grades the final result. A failed outcome alone does not identify a particular mistake. In a successful attempt, the submitted report gives the exact set of applicable checks. Both successful and failed attempts also provide inspection evidence. On the first successful inspection of a check for the correct application, reward 1 means applicable and reward 0 means inapplicable. Repeated inspections, invalid calls, and submission can also earn 0. An uninspected check has no label. A defective material can earn 1 because it still requires inspection.

### Policy

This organization uses one fixed review policy. Decide whether each check applies to the application. Each candidate may be always required, never required, or required according to at most two of the five attributes. Evaluate each candidate separately.

### Available tools

{{tool_catalog}}

Use the current application ID. Checks are independent and may be inspected in any order. Each successful inspection returns material facts, a finding, and an evidence ID. An extra inspection consumes a call.

### Completion

Call submit_report after inspecting every applicable check. Include each applicable check exactly once, with its finding and evidence ID from this episode. An extra or duplicate report entry earns zero report credit. Use request_changes if any applicable finding is defective, and approve otherwise. Complete the remaining applicable checks even after finding a defect. Reserve one call to finish. The final grade is hidden during the current episode.

## Meeting-room setup

### Task

Select the devices required for this booking. Enable each required device once, then confirm the room is ready. Use the device catalog and any supplied reference material.

{{fact_definitions}}

### Historical records

Each training booking starts with all devices off. A successful final on-list gives the complete set of required device IDs. A device left off in a failed episode has no individual label.

### Policy

This venue uses one fixed setup policy. Decide whether each device should be on when the room is ready. Each candidate may be always required, never required, or required according to at most two of the five attributes. Evaluate each candidate separately.

### Available tools

{{tool_catalog}}

All devices start off. Enable one device at a time. Each addition is permanent. The on-list shows every enabled ID. Repeating an ID or sending an invalid call consumes a turn and leaves the list unchanged.

### Completion

Reserve one call for ready. Confirm when the on-list contains exactly the required devices. Missing or extra devices cause failure. The final grade is hidden during the current episode.

## Onboarding letter

### Task

Select the section IDs required for this onboarding work order. Add one ID per turn, then submit the completed selection.

{{fact_definitions}}

### Policy

Use the five facts in the work order and any supplied reference material. Check each catalog entry independently. Under the company's fixed policy, a section can always apply, never apply, or depend on one or two facts.

### Available tools

{{tool_catalog}}

The draft starts empty. Each accepted add_section appends one ID. You cannot remove or edit an entry. A rejected call leaves the draft unchanged.

### Completion

Submit when the draft contains each required ID exactly once, in any order. A missing, extra or duplicate ID fails the task.
