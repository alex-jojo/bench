# BR01 outbound traceability rules

Use the current task and actual tool observations to obtain the records. Every ID and email must come from the task or a tool observation.

1. Identify the customer by both name and region. Use that customer's customer_id for the order lookup.
2. Filter the customer's orders to status=completed, then choose the latest by placed_at, the placement time. A newer incomplete order does not qualify. Do not sort by completed_at.
3. Within the selected order_id, find the line whose sku equals the requested SKU and obtain its line_id. A line for another SKU cannot substitute.
4. Find a shipment for the same order and line_id with purpose=fulfilment. Exclude cancelled and superseded shipments. Its warehouse_id is the actual shipping warehouse. Neither the customer's default_warehouse_id nor the first parcel for the whole order establishes this relationship.
5. Find the assignment at that warehouse with role=warehouse_outbound_duty and valid_from <= the specified time < valid_to. A null valid_to means the assignment has no end. The static manager, other roles and assignments outside that time do not qualify.
6. Look up the person using the selected assignment's person_id and read work_email. If you have also looked up a manager or another person, use the email belonging to the person in the selected assignment.
7. Call submit_answer with an answer object containing order_id, warehouse_id, person_id and email from the same chain. A complete correct submission ends the task.

The configuration guarantees one matching target at each step. You may use filtered lookups or select from a list of candidates. Reuse records already obtained. All arguments must come from the current task or earlier observations, and actual tool results determine the records.
