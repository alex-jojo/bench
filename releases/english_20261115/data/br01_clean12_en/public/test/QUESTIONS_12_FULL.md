# BR01 CF01–CF12: clean workflow questions

Each model request receives only the current question and available tools. Reference paths, answers and process scores are withheld.

## CF01

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-53771a",
      "region": "East China",
      "sku": "TM-AA4F0",
      "at": "2027-07-19T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-AA4F0 for customer Company-53771a in East China, and the email of the person on outbound duty at that warehouse at 2027-07-19T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "get_customer",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "get_warehouse",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_customer",
        "description": "Read a customer record, including its default warehouse reference.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_warehouse",
        "description": "Read a warehouse record and its static manager_person_id.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF02

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-32e721",
      "region": "East China",
      "sku": "TM-A1452",
      "at": "2027-07-22T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-A1452 for customer Company-32e721 in East China, and the email of the person on outbound duty at that warehouse at 2027-07-22T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "get_customer",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "get_warehouse",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_customer",
        "description": "Read a customer record, including its default warehouse reference.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_warehouse",
        "description": "Read a warehouse record and its static manager_person_id.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF03

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-77000e",
      "region": "East China",
      "sku": "TM-6A5BD",
      "at": "2027-07-25T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-6A5BD for customer Company-77000e in East China, and the email of the person on outbound duty at that warehouse at 2027-07-25T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "get_customer",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "get_warehouse",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_customer",
        "description": "Read a customer record, including its default warehouse reference.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_warehouse",
        "description": "Read a warehouse record and its static manager_person_id.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF04

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-091c02",
      "region": "East China",
      "sku": "TM-2ADEC",
      "at": "2027-07-28T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-2ADEC for customer Company-091c02 in East China, and the email of the person on outbound duty at that warehouse at 2027-07-28T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "get_customer",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "get_warehouse",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_customer",
        "description": "Read a customer record, including its default warehouse reference.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_warehouse",
        "description": "Read a warehouse record and its static manager_person_id.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF05

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-45e021",
      "region": "East China",
      "sku": "TM-FB92D",
      "at": "2027-07-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-FB92D for customer Company-45e021 in East China, and the email of the person on outbound duty at that warehouse at 2027-07-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_2a6b7245280a",
            "name": "Company-45e021",
            "region": "East China",
            "default_warehouse_id": "WH_bb921deff153"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_bdd9e6527c72",
            "customer_id": "C_2a6b7245280a",
            "status": "completed",
            "placed_at": "2027-07-23T09:00:00+08:00",
            "completed_at": "2027-07-26T09:00:00+08:00"
          }
        }
      ],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "get_customer",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "get_warehouse",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_customer",
        "description": "Read a customer record, including its default warehouse reference.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_warehouse",
        "description": "Read a warehouse record and its static manager_person_id.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF06

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-b3b617",
      "region": "East China",
      "sku": "TM-75275",
      "at": "2027-08-03T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-75275 for customer Company-b3b617 in East China, and the email of the person on outbound duty at that warehouse at 2027-08-03T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_80f7d42cb0af",
            "name": "Company-b3b617",
            "region": "East China",
            "default_warehouse_id": "WH_a582e81aafb7"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_409b4987dfee",
            "customer_id": "C_80f7d42cb0af",
            "status": "completed",
            "placed_at": "2027-07-26T09:00:00+08:00",
            "completed_at": "2027-07-29T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_409b4987dfee",
            "order_id": "O_409b4987dfee",
            "sku": "TM-75275",
            "quantity": 2
          }
        }
      ],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "get_customer",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "get_warehouse",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_customer",
        "description": "Read a customer record, including its default warehouse reference.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_warehouse",
        "description": "Read a warehouse record and its static manager_person_id.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF07

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-a74752",
      "region": "East China",
      "sku": "TM-FEE72",
      "at": "2027-08-06T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-FEE72 for customer Company-a74752 in East China, and the email of the person on outbound duty at that warehouse at 2027-08-06T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_a6726bb7db63",
            "name": "Company-a74752",
            "region": "East China",
            "default_warehouse_id": "WH_b86e7ba7f585"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_f526ef525907",
            "customer_id": "C_a6726bb7db63",
            "status": "completed",
            "placed_at": "2027-07-29T09:00:00+08:00",
            "completed_at": "2027-08-01T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_f526ef525907",
            "order_id": "O_f526ef525907",
            "sku": "TM-FEE72",
            "quantity": 2
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_f526ef525907",
            "order_id": "O_f526ef525907",
            "order_line_ids": [
              "L_f526ef525907"
            ],
            "warehouse_id": "WH_646b340dc7b4",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-07-30T09:00:00+08:00",
            "delivered_at": "2027-08-01T09:00:00+08:00"
          }
        }
      ],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "get_customer",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "get_warehouse",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_customer",
        "description": "Read a customer record, including its default warehouse reference.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_warehouse",
        "description": "Read a warehouse record and its static manager_person_id.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF08

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-a74752",
      "region": "East China",
      "sku": "TM-FEE72",
      "at": "2027-08-06T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-FEE72 for customer Company-a74752 in East China, and the email of the person on outbound duty at that warehouse at 2027-08-06T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_a6726bb7db63",
            "name": "Company-a74752",
            "region": "East China",
            "default_warehouse_id": "WH_b86e7ba7f585"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_f526ef525907",
            "customer_id": "C_a6726bb7db63",
            "status": "completed",
            "placed_at": "2027-07-29T09:00:00+08:00",
            "completed_at": "2027-08-01T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_f526ef525907",
            "order_id": "O_f526ef525907",
            "sku": "TM-FEE72",
            "quantity": 2
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_f526ef525907",
            "order_id": "O_f526ef525907",
            "order_line_ids": [
              "L_f526ef525907"
            ],
            "warehouse_id": "WH_646b340dc7b4",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-07-30T09:00:00+08:00",
            "delivered_at": "2027-08-01T09:00:00+08:00"
          }
        }
      ],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "get_customer",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_customer",
        "description": "Read a customer record, including its default warehouse reference.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF09

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-45e021",
      "region": "East China",
      "sku": "TM-FB92D",
      "at": "2027-07-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-FB92D for customer Company-45e021 in East China, and the email of the person on outbound duty at that warehouse at 2027-07-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_2a6b7245280a",
            "name": "Company-45e021",
            "region": "East China",
            "default_warehouse_id": "WH_bb921deff153"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_bdd9e6527c72",
            "customer_id": "C_2a6b7245280a",
            "status": "completed",
            "placed_at": "2027-07-23T09:00:00+08:00",
            "completed_at": "2027-07-26T09:00:00+08:00"
          }
        }
      ],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "get_warehouse",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_warehouse",
        "description": "Read a warehouse record and its static manager_person_id.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF10

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-53771a",
      "region": "East China",
      "sku": "TM-AA4F0",
      "at": "2027-07-19T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-AA4F0 for customer Company-53771a in East China, and the email of the person on outbound duty at that warehouse at 2027-07-19T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF11

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-b3b617",
      "region": "East China",
      "sku": "TM-75275",
      "at": "2027-08-03T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-75275 for customer Company-b3b617 in East China, and the email of the person on outbound duty at that warehouse at 2027-08-03T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_80f7d42cb0af",
            "name": "Company-b3b617",
            "region": "East China",
            "default_warehouse_id": "WH_a582e81aafb7"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_409b4987dfee",
            "customer_id": "C_80f7d42cb0af",
            "status": "completed",
            "placed_at": "2027-07-26T09:00:00+08:00",
            "completed_at": "2027-07-29T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_409b4987dfee",
            "order_id": "O_409b4987dfee",
            "sku": "TM-75275",
            "quantity": 2
          }
        }
      ],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "get_customer",
      "list_orders",
      "get_order",
      "get_shipment",
      "get_warehouse",
      "list_assignments",
      "get_assignment",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_customer",
        "description": "Read a customer record, including its default warehouse reference.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_warehouse",
        "description": "Read a warehouse record and its static manager_person_id.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_assignments",
        "description": "List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            },
            "role": {
              "type": [
                "string",
                "null"
              ]
            },
            "at": {
              "type": [
                "string",
                "null"
              ]
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_assignment",
        "description": "Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.",
        "parameters": {
          "type": "object",
          "properties": {
            "assignment_id": {
              "type": "string"
            }
          },
          "required": [
            "assignment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```

## CF12

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-a74752",
      "region": "East China",
      "sku": "TM-FEE72",
      "at": "2027-08-06T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-FEE72 for customer Company-a74752 in East China, and the email of the person on outbound duty at that warehouse at 2027-08-06T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_a6726bb7db63",
            "name": "Company-a74752",
            "region": "East China",
            "default_warehouse_id": "WH_b86e7ba7f585"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_f526ef525907",
            "customer_id": "C_a6726bb7db63",
            "status": "completed",
            "placed_at": "2027-07-29T09:00:00+08:00",
            "completed_at": "2027-08-01T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_f526ef525907",
            "order_id": "O_f526ef525907",
            "sku": "TM-FEE72",
            "quantity": 2
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_f526ef525907",
            "order_id": "O_f526ef525907",
            "order_line_ids": [
              "L_f526ef525907"
            ],
            "warehouse_id": "WH_646b340dc7b4",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-07-30T09:00:00+08:00",
            "delivered_at": "2027-08-01T09:00:00+08:00"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_bc044c7e35ff",
            "warehouse_id": "WH_646b340dc7b4",
            "role": "warehouse_outbound_duty",
            "person_id": "P_d58d06d07cf1",
            "valid_from": "2027-08-02T09:00:00+08:00",
            "valid_to": null
          }
        }
      ],
      "additional_records": []
    },
    "enabled_tools": [
      "search_customers",
      "get_customer",
      "list_orders",
      "get_order",
      "list_order_lines",
      "get_order_line",
      "get_shipment",
      "get_warehouse",
      "get_person",
      "submit_answer",
      "list_line_shipments"
    ]
  },
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "search_customers",
        "description": "Find customers by exact name and region.",
        "parameters": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string"
            },
            "region": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "region"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_customer",
        "description": "Read a customer record, including its default warehouse reference.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_orders",
        "description": "List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.",
        "parameters": {
          "type": "object",
          "properties": {
            "customer_id": {
              "type": "string"
            },
            "status": {
              "type": [
                "string",
                "null"
              ]
            },
            "order_by": {
              "type": "string"
            },
            "descending": {
              "type": "boolean"
            },
            "limit": {
              "type": [
                "integer",
                "null"
              ],
              "minimum": 1
            }
          },
          "required": [
            "customer_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order",
        "description": "Read the customer reference, status, placement time and completion time of an order.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_order_lines",
        "description": "List order lines, optionally filtered by SKU. Their return order does not indicate priority.",
        "parameters": {
          "type": "object",
          "properties": {
            "order_id": {
              "type": "string"
            },
            "sku": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "order_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_order_line",
        "description": "Read an order line's order reference, SKU and quantity.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_shipment",
        "description": "Read a shipment's order, order lines, actual warehouse, purpose and status.",
        "parameters": {
          "type": "object",
          "properties": {
            "shipment_id": {
              "type": "string"
            }
          },
          "required": [
            "shipment_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_warehouse",
        "description": "Read a warehouse record and its static manager_person_id.",
        "parameters": {
          "type": "object",
          "properties": {
            "warehouse_id": {
              "type": "string"
            }
          },
          "required": [
            "warehouse_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "get_person",
        "description": "Read the person's name and work_email.",
        "parameters": {
          "type": "object",
          "properties": {
            "person_id": {
              "type": "string"
            }
          },
          "required": [
            "person_id"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "submit_answer",
        "description": "Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.",
        "parameters": {
          "type": "object",
          "properties": {
            "answer": {
              "type": "object"
            }
          },
          "required": [
            "answer"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "list_line_shipments",
        "description": "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        "parameters": {
          "type": "object",
          "properties": {
            "line_id": {
              "type": "string"
            },
            "purpose": {
              "type": [
                "string",
                "null"
              ]
            },
            "valid_only": {
              "type": "boolean"
            }
          },
          "required": [
            "line_id"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "tool_call_budget": 14,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  }
}
```
