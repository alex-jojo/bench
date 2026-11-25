# System prompts for four rule-learning environments

Each environment section below contains one complete proposed system message. Historical records, when supplied by the experimental condition, follow the message body.

## Gift-box packing

### Task

Pack and seal the gift box for the current order. The shelf lists the available items. Use the current observation and any supplied reference material.

### Historical records

Each recorded attempt is a separate episode. Its task_success grades the final result. A failed outcome alone does not identify a particular mistake. In a successful attempt, the sealed box shows exactly which items were required and how many units of each. When two attempts have the same order attributes, compare the quantities in their final boxes.

### Policy

This store uses one fixed packing policy. The five order attributes are birthday, member, first_order, gift_wrap, and courier. For courier, true means delivery and false means pickup. Decide whether each shelf item belongs in the box. Each candidate may be always required, never required, or required according to at most two of the five attributes. Evaluate each candidate separately.

### Available tools

- pack(item) — item is one shelf ID (string).
- seal() — takes an empty arguments object.

The box starts empty. Each pack call adds one unit, even if that item is already present. Items cannot be removed. The observation shows the box, the remaining calls, and the session status.

### Strict action protocol

Read the latest observation and choose exactly one action from the tool catalog.
Your entire final response must be one valid JSON object with exactly two keys, "tool" and "arguments". Use the listed tool name as a string and put its named parameters in the arguments object. For a tool without parameters, use an empty arguments object.
Start the response with { and stop at its matching }. Never send a second object, a JSON array of calls, a Markdown fence, comments, or explanatory text.

Wait for the environment's observation before choosing the next action. Use the observed state and remaining budget. If a call is rejected, use the returned state to recover. Avoid repeating completed work.
The budget is 12 calls, including rejected calls and the final action. Reserve one call to finish. Send the final action on its own turn once the completion conditions are met.

### Completion

Call seal when the box contains exactly one unit of every required item and no other items. Packing order is unrestricted. Reserve one call to finish. The final grade is hidden during the current episode.

## Supplier review

### Task

Review the current supplier application and submit a report. The inspect tool description explains each check. Use the current observation and any supplied reference material.

### Historical records

Each recorded attempt is a separate episode. Its task_success grades the final result. A failed outcome alone does not identify a particular mistake. In a successful attempt, the submitted report gives the exact set of applicable checks. Both successful and failed attempts also provide inspection evidence. On the first successful inspection of a check for the correct application, reward 1 means applicable and reward 0 means inapplicable. Repeated inspections, invalid calls, and submission can also earn 0. An uninspected check has no label. A defective material can earn 1 because it still requires inspection.

### Policy

This organization uses one fixed review policy. The five application attributes are settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Decide whether each check applies to the application. Each candidate may be always required, never required, or required according to at most two of the five attributes. Evaluate each candidate separately.

### Tool use

Send exactly one JSON tool call per turn and wait for the observation. The budget is 12 calls, including invalid calls and the final call.

```jsonl
{"tool":"inspect","arguments":{"application_id":"<application ID>","check_id":"<check ID>"}}
{"tool":"submit_report","arguments":{"application_id":"<application ID>","report":{"checks":[{"check_id":"<check ID>","finding":"<observed finding>","evidence_id":"<observed evidence ID>"}],"decision":"<approve or request_changes>"}}}
```

Use the current application ID. Checks are independent and may be inspected in any order. Each successful inspection returns material facts, a finding, and an evidence ID. The live observation omits process rewards. An extra inspection consumes a call.

### Completion

Call submit_report after inspecting every applicable check. Include each applicable check exactly once, with its finding and evidence ID from this episode. An extra or duplicate report entry earns zero report credit. Use request_changes if any applicable finding is defective, and approve otherwise. Complete the remaining applicable checks even after finding a defect. Reserve one call to finish. The final grade is hidden during the current episode.

## Meeting-room setup

### Task

Set up the room for the current booking and confirm that it is ready. The device catalog identifies the switches. Use the current observation and any supplied reference material.

### Historical records

Each recorded attempt is a separate episode. Its task_success grades the final result. A failed outcome alone does not identify a particular mistake. In a successful attempt, the final on-list gives the exact target state of every device, including any device that started in the correct state. When two attempts have the same booking attributes, compare their final on-lists, even if their starting settings differ.

### Policy

This venue uses one fixed setup policy. The five booking attributes are presentation, remote_attendees, training, large_meeting, and breakout_groups. Decide whether each device should be on when the room is ready. Each candidate may be always required, never required, or required according to at most two of the five attributes. Evaluate each candidate separately.

### Tool use

Send exactly one JSON tool call per turn and wait for the observation. The budget is 12 calls, including invalid calls and the final call.

```jsonl
{"tool":"set_device","arguments":{"device":"<device ID>","on":true}}
{"tool":"set_device","arguments":{"device":"<device ID>","on":false}}
{"tool":"ready","arguments":{}}
```

The room starts in the state shown in the booking observation. The on-list contains every device currently on. Set one switch at a time and read the updated list. Setting a switch to its current state leaves it there. If ok is false, no switch changed.

### Completion

Call ready when every required device is on and every other device is off. If the starting state already matches the target, call ready immediately. Reserve one call to finish. The final grade is hidden during the current episode.

## Onboarding letter

### Task

Prepare and submit the onboarding letter for the employee in the work order. The catalog lists the available sections and their fields. Use the current observation and any supplied reference material.

### Historical records

Each recorded attempt is a separate episode. Its task_success grades the final result. A failed outcome alone does not identify a particular mistake. In a successful attempt, the final draft gives the exact set of required sections, with the correct values for that employee. When two attempts use the same work order, compare both the section IDs and their field values. A letter can fail with the right section IDs if a field value is wrong.

### Policy

This company uses one fixed policy for including sections. The five work-order attributes are cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote. Decide whether each catalog section belongs in the letter. The reference sheet supplies values for all sections, including those that do not apply. Each candidate may be always required, never required, or required according to at most two of the five attributes. Evaluate each candidate separately.

### Tool use

Send exactly one JSON tool call per turn and wait for the observation. The budget is 12 calls, including invalid calls and the final call.

```jsonl
{"tool":"write_section","arguments":{"section":"<catalog ID>","fields":{"<field name>":"<reference value>"}}}
{"tool":"submit","arguments":{}}
```

The draft starts empty. For each write_section call, supply exactly the field names listed for that section and copy their string values from the current work order. Each valid write appends one copy. There is no edit or remove action. If ok is false, the draft is unchanged.

### Completion

Call submit when the draft contains exactly one copy of every required section, with all its fields correct. Section order is unrestricted. An extra or duplicate section earns zero credit. Each required section earns credit only when all its fields are correct. Reserve one call to finish. The final grade is hidden during the current episode.
