# Twelve workflow test questions

Only the public task and initial observation are shown. Author answers, reference paths and internal process scores are withheld.

## WF01

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-c7d1e1",
      "region": "East China",
      "sku": "TM-A749B",
      "at": "2027-01-30T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-A749B for customer Company-c7d1e1 in East China, and the email of the person on outbound duty at that warehouse at 2027-01-30T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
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

## WF02

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-7e68b6",
      "region": "East China",
      "sku": "TM-5BFAC",
      "at": "2027-02-02T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-5BFAC for customer Company-7e68b6 in East China, and the email of the person on outbound duty at that warehouse at 2027-02-02T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_8973ff526c9e",
            "name": "Company-7e68b6",
            "region": "East China",
            "default_warehouse_id": "WH_660c92cc47e0"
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

## WF03

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-689583",
      "region": "East China",
      "sku": "TM-2FFA9",
      "at": "2027-02-05T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-2FFA9 for customer Company-689583 in East China, and the email of the person on outbound duty at that warehouse at 2027-02-05T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_01e99e75b64a",
            "name": "Company-689583",
            "region": "East China",
            "default_warehouse_id": "WH_1dc0f609441c"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_46ebbc7be146",
            "customer_id": "C_01e99e75b64a",
            "status": "completed",
            "placed_at": "2027-01-28T09:00:00+08:00",
            "completed_at": "2027-01-31T09:00:00+08:00"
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

## WF04

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-ff9e76",
      "region": "East China",
      "sku": "TM-F650B",
      "at": "2027-02-08T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-F650B for customer Company-ff9e76 in East China, and the email of the person on outbound duty at that warehouse at 2027-02-08T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_5c7ead8cefa3",
            "name": "Company-ff9e76",
            "region": "East China",
            "default_warehouse_id": "WH_9b3ba6af32de"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_2e190e04cb84",
            "customer_id": "C_5c7ead8cefa3",
            "status": "completed",
            "placed_at": "2027-01-31T09:00:00+08:00",
            "completed_at": "2027-02-03T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_2e190e04cb84",
            "order_id": "O_2e190e04cb84",
            "sku": "TM-F650B",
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

## WF05

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-fde60a",
      "region": "East China",
      "sku": "TM-17EFA",
      "at": "2027-02-11T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-17EFA for customer Company-fde60a in East China, and the email of the person on outbound duty at that warehouse at 2027-02-11T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_af997fb389a6",
            "name": "Company-fde60a",
            "region": "East China",
            "default_warehouse_id": "WH_686122c906b4"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_8184960f56f5",
            "customer_id": "C_af997fb389a6",
            "status": "completed",
            "placed_at": "2027-02-03T09:00:00+08:00",
            "completed_at": "2027-02-06T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_8184960f56f5",
            "order_id": "O_8184960f56f5",
            "sku": "TM-17EFA",
            "quantity": 2
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_8184960f56f5",
            "order_id": "O_8184960f56f5",
            "order_line_ids": [
              "L_8184960f56f5"
            ],
            "warehouse_id": "WH_3116bb196b1b",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-02-04T09:00:00+08:00",
            "delivered_at": "2027-02-06T09:00:00+08:00"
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

## WF06

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-df399c",
      "region": "East China",
      "sku": "TM-78791",
      "at": "2027-02-14T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-78791 for customer Company-df399c in East China, and the email of the person on outbound duty at that warehouse at 2027-02-14T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_651743c7aaf0",
            "name": "Company-df399c",
            "region": "East China",
            "default_warehouse_id": "WH_3e34df37cd22"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_886ecf530c9d",
            "customer_id": "C_651743c7aaf0",
            "status": "completed",
            "placed_at": "2027-02-06T09:00:00+08:00",
            "completed_at": "2027-02-09T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_886ecf530c9d",
            "order_id": "O_886ecf530c9d",
            "sku": "TM-78791",
            "quantity": 2
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_886ecf530c9d",
            "order_id": "O_886ecf530c9d",
            "order_line_ids": [
              "L_886ecf530c9d"
            ],
            "warehouse_id": "WH_8eddecf2770f",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-02-07T09:00:00+08:00",
            "delivered_at": "2027-02-09T09:00:00+08:00"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_099117fd44aa",
            "warehouse_id": "WH_8eddecf2770f",
            "role": "warehouse_outbound_duty",
            "person_id": "P_7a713ef0bc91",
            "valid_from": "2027-02-10T09:00:00+08:00",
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

## WF07

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-ff9e76",
      "region": "East China",
      "sku": "TM-F650B",
      "at": "2027-02-08T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-F650B for customer Company-ff9e76 in East China, and the email of the person on outbound duty at that warehouse at 2027-02-08T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_5c7ead8cefa3",
            "name": "Company-ff9e76",
            "region": "East China",
            "default_warehouse_id": "WH_9b3ba6af32de"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_2e190e04cb84",
            "customer_id": "C_5c7ead8cefa3",
            "status": "completed",
            "placed_at": "2027-01-31T09:00:00+08:00",
            "completed_at": "2027-02-03T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_2e190e04cb84",
            "order_id": "O_2e190e04cb84",
            "sku": "TM-F650B",
            "quantity": 2
          }
        }
      ],
      "additional_records": [
        {
          "table": "warehouses",
          "record": {
            "id": "WH_9b3ba6af32de",
            "name": "Warehouse-3dee3",
            "manager_person_id": "P_00d3cfeb644f"
          }
        }
      ]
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

## WF08

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-fde60a",
      "region": "East China",
      "sku": "TM-17EFA",
      "at": "2027-02-11T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-17EFA for customer Company-fde60a in East China, and the email of the person on outbound duty at that warehouse at 2027-02-11T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_af997fb389a6",
            "name": "Company-fde60a",
            "region": "East China",
            "default_warehouse_id": "WH_686122c906b4"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_8184960f56f5",
            "customer_id": "C_af997fb389a6",
            "status": "completed",
            "placed_at": "2027-02-03T09:00:00+08:00",
            "completed_at": "2027-02-06T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_8184960f56f5",
            "order_id": "O_8184960f56f5",
            "sku": "TM-17EFA",
            "quantity": 2
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_8184960f56f5",
            "order_id": "O_8184960f56f5",
            "order_line_ids": [
              "L_8184960f56f5"
            ],
            "warehouse_id": "WH_3116bb196b1b",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-02-04T09:00:00+08:00",
            "delivered_at": "2027-02-06T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "warehouses",
          "record": {
            "id": "WH_3116bb196b1b",
            "name": "Warehouse-46b09",
            "manager_person_id": "P_7e2c42163bf8"
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_7e2c42163bf8",
            "name": "Person-214b5",
            "work_email": "contact.c6f03fc177a166a5@example.com"
          }
        }
      ]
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

## WF09

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-ff9e76",
      "region": "East China",
      "sku": "TM-F650B",
      "at": "2027-02-08T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-F650B for customer Company-ff9e76 in East China, and the email of the person on outbound duty at that warehouse at 2027-02-08T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_5c7ead8cefa3",
            "name": "Company-ff9e76",
            "region": "East China",
            "default_warehouse_id": "WH_9b3ba6af32de"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_2e190e04cb84",
            "customer_id": "C_5c7ead8cefa3",
            "status": "completed",
            "placed_at": "2027-01-31T09:00:00+08:00",
            "completed_at": "2027-02-03T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_2e190e04cb84",
            "order_id": "O_2e190e04cb84",
            "sku": "TM-F650B",
            "quantity": 2
          }
        }
      ],
      "additional_records": [
        {
          "table": "shipments",
          "record": {
            "id": "S_1db10c4b083e",
            "order_id": "O_2e190e04cb84",
            "order_line_ids": [
              "L_1db10c4b083e"
            ],
            "warehouse_id": "WH_0a94dd40857f",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-02-01T09:00:00+08:00",
            "delivered_at": "2027-02-03T09:00:00+08:00"
          }
        }
      ]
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

## WF10

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-fde60a",
      "region": "East China",
      "sku": "TM-17EFA",
      "at": "2027-02-11T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-17EFA for customer Company-fde60a in East China, and the email of the person on outbound duty at that warehouse at 2027-02-11T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_af997fb389a6",
            "name": "Company-fde60a",
            "region": "East China",
            "default_warehouse_id": "WH_686122c906b4"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_8184960f56f5",
            "customer_id": "C_af997fb389a6",
            "status": "completed",
            "placed_at": "2027-02-03T09:00:00+08:00",
            "completed_at": "2027-02-06T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_8184960f56f5",
            "order_id": "O_8184960f56f5",
            "sku": "TM-17EFA",
            "quantity": 2
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_8184960f56f5",
            "order_id": "O_8184960f56f5",
            "order_line_ids": [
              "L_8184960f56f5"
            ],
            "warehouse_id": "WH_3116bb196b1b",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-02-04T09:00:00+08:00",
            "delivered_at": "2027-02-06T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "assignments",
          "record": {
            "id": "ASG_63668481c372",
            "warehouse_id": "WH_686122c906b4",
            "role": "warehouse_outbound_duty",
            "person_id": "P_6c6babeecea2",
            "valid_from": "2027-02-07T09:00:00+08:00",
            "valid_to": null
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_6c6babeecea2",
            "name": "Person-ad6cc",
            "work_email": "contact.65927322aa96dbc8@example.com"
          }
        }
      ]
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

## WF11

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-fde60a",
      "region": "East China",
      "sku": "TM-17EFA",
      "at": "2027-02-11T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-17EFA for customer Company-fde60a in East China, and the email of the person on outbound duty at that warehouse at 2027-02-11T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_af997fb389a6",
            "name": "Company-fde60a",
            "region": "East China",
            "default_warehouse_id": "WH_686122c906b4"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_8184960f56f5",
            "customer_id": "C_af997fb389a6",
            "status": "completed",
            "placed_at": "2027-02-03T09:00:00+08:00",
            "completed_at": "2027-02-06T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_8184960f56f5",
            "order_id": "O_8184960f56f5",
            "sku": "TM-17EFA",
            "quantity": 2
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_8184960f56f5",
            "order_id": "O_8184960f56f5",
            "order_line_ids": [
              "L_8184960f56f5"
            ],
            "warehouse_id": "WH_3116bb196b1b",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-02-04T09:00:00+08:00",
            "delivered_at": "2027-02-06T09:00:00+08:00"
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

## WF12

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-df399c",
      "region": "East China",
      "sku": "TM-78791",
      "at": "2027-02-14T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-78791 for customer Company-df399c in East China, and the email of the person on outbound duty at that warehouse at 2027-02-14T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_651743c7aaf0",
            "name": "Company-df399c",
            "region": "East China",
            "default_warehouse_id": "WH_3e34df37cd22"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_886ecf530c9d",
            "customer_id": "C_651743c7aaf0",
            "status": "completed",
            "placed_at": "2027-02-06T09:00:00+08:00",
            "completed_at": "2027-02-09T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_886ecf530c9d",
            "order_id": "O_886ecf530c9d",
            "sku": "TM-78791",
            "quantity": 2
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_886ecf530c9d",
            "order_id": "O_886ecf530c9d",
            "order_line_ids": [
              "L_886ecf530c9d"
            ],
            "warehouse_id": "WH_8eddecf2770f",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-02-07T09:00:00+08:00",
            "delivered_at": "2027-02-09T09:00:00+08:00"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_099117fd44aa",
            "warehouse_id": "WH_8eddecf2770f",
            "role": "warehouse_outbound_duty",
            "person_id": "P_7a713ef0bc91",
            "valid_from": "2027-02-10T09:00:00+08:00",
            "valid_to": null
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
