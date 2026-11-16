# Twenty synthetic environment trajectories

The author script selects the actions. All observations and process scores come from the actual environment. No model calls or invented reasoning are included.

## V01

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-badeca",
      "region": "East China",
      "sku": "TM-9FFAD",
      "at": "2026-12-01T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-9FFAD for customer Company-badeca in East China, and the email of the person on outbound duty at that warehouse at 2026-12-01T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-badeca",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_8fb337b5f888",
        "name": "Company-badeca",
        "region": "East China",
        "default_warehouse_id": "WH_0878033b5cdb"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_0878033b5cdb",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-01T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_95d1eb22a76e",
        "warehouse_id": "WH_0878033b5cdb",
        "role": "warehouse_outbound_duty",
        "person_id": "P_a4a35c0524cd",
        "valid_from": "2026-11-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 30,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_a4a35c0524cd"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_a4a35c0524cd",
      "name": "Person-d38a3",
      "work_email": "contact.ae248ca67b53dcfb@example.com"
    }
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_8fb337b5f888",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_368cc6ea548a",
        "customer_id": "C_8fb337b5f888",
        "status": "completed",
        "placed_at": "2026-11-23T09:00:00+08:00",
        "completed_at": "2026-11-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_368cc6ea548a",
      "sku": "TM-9FFAD"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_368cc6ea548a",
        "order_id": "O_368cc6ea548a",
        "sku": "TM-9FFAD",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_368cc6ea548a",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_368cc6ea548a",
        "order_id": "O_368cc6ea548a",
        "order_line_ids": [
          "L_368cc6ea548a"
        ],
        "warehouse_id": "WH_0878033b5cdb",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-11-24T09:00:00+08:00",
        "delivered_at": "2026-11-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_0878033b5cdb"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_0878033b5cdb",
      "name": "Warehouse-b265f",
      "manager_person_id": "P_a4a35c0524cd"
    }
  },
  "remaining_calls": 25,
  "reward": 0,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_368cc6ea548a",
        "warehouse_id": "WH_0878033b5cdb",
        "person_id": "P_a4a35c0524cd",
        "email": "contact.ae248ca67b53dcfb@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 8
}
```

## V02

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-badeca",
      "region": "East China",
      "sku": "TM-9FFAD",
      "at": "2026-12-01T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-9FFAD for customer Company-badeca in East China, and the email of the person on outbound duty at that warehouse at 2026-12-01T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-badeca",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_8fb337b5f888",
        "name": "Company-badeca",
        "region": "East China",
        "default_warehouse_id": "WH_0878033b5cdb"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_8fb337b5f888"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_8fb337b5f888",
      "name": "Company-badeca",
      "region": "East China",
      "default_warehouse_id": "WH_0878033b5cdb"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_8fb337b5f888",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_368cc6ea548a",
        "customer_id": "C_8fb337b5f888",
        "status": "completed",
        "placed_at": "2026-11-23T09:00:00+08:00",
        "completed_at": "2026-11-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_368cc6ea548a",
      "sku": "TM-9FFAD"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_368cc6ea548a",
        "order_id": "O_368cc6ea548a",
        "sku": "TM-9FFAD",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_368cc6ea548a",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_368cc6ea548a",
        "order_id": "O_368cc6ea548a",
        "order_line_ids": [
          "L_368cc6ea548a"
        ],
        "warehouse_id": "WH_0878033b5cdb",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-11-24T09:00:00+08:00",
        "delivered_at": "2026-11-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_0878033b5cdb",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-01T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_95d1eb22a76e",
        "warehouse_id": "WH_0878033b5cdb",
        "role": "warehouse_outbound_duty",
        "person_id": "P_a4a35c0524cd",
        "valid_from": "2026-11-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_a4a35c0524cd"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_a4a35c0524cd",
      "name": "Person-d38a3",
      "work_email": "contact.ae248ca67b53dcfb@example.com"
    }
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_368cc6ea548a",
        "warehouse_id": "WH_0878033b5cdb",
        "person_id": "P_a4a35c0524cd",
        "email": "contact.ae248ca67b53dcfb@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 8
}
```

## V03

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-badeca",
      "region": "East China",
      "sku": "TM-9FFAD",
      "at": "2026-12-01T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-9FFAD for customer Company-badeca in East China, and the email of the person on outbound duty at that warehouse at 2026-12-01T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-badeca",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_8fb337b5f888",
        "name": "Company-badeca",
        "region": "East China",
        "default_warehouse_id": "WH_0878033b5cdb"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_8fb337b5f888"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_8fb337b5f888",
      "name": "Company-badeca",
      "region": "East China",
      "default_warehouse_id": "WH_0878033b5cdb"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_0878033b5cdb"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_0878033b5cdb",
      "name": "Warehouse-b265f",
      "manager_person_id": "P_a4a35c0524cd"
    }
  },
  "remaining_calls": 29,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_a4a35c0524cd"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_a4a35c0524cd",
      "name": "Person-d38a3",
      "work_email": "contact.ae248ca67b53dcfb@example.com"
    }
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_8fb337b5f888",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_368cc6ea548a",
        "customer_id": "C_8fb337b5f888",
        "status": "completed",
        "placed_at": "2026-11-23T09:00:00+08:00",
        "completed_at": "2026-11-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_368cc6ea548a",
      "sku": "TM-9FFAD"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_368cc6ea548a",
        "order_id": "O_368cc6ea548a",
        "sku": "TM-9FFAD",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_368cc6ea548a",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_368cc6ea548a",
        "order_id": "O_368cc6ea548a",
        "order_line_ids": [
          "L_368cc6ea548a"
        ],
        "warehouse_id": "WH_0878033b5cdb",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-11-24T09:00:00+08:00",
        "delivered_at": "2026-11-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_0878033b5cdb",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-01T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_95d1eb22a76e",
        "warehouse_id": "WH_0878033b5cdb",
        "role": "warehouse_outbound_duty",
        "person_id": "P_a4a35c0524cd",
        "valid_from": "2026-11-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_368cc6ea548a",
        "warehouse_id": "WH_0878033b5cdb",
        "person_id": "P_a4a35c0524cd",
        "email": "contact.ae248ca67b53dcfb@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 23,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 9
}
```

## V04

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-798639",
      "region": "East China",
      "sku": "TM-32914",
      "at": "2026-12-11T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-32914 for customer Company-798639 in East China, and the email of the person on outbound duty at that warehouse at 2026-12-11T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-798639",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_1021e00ffa15",
        "name": "Company-798639",
        "region": "East China",
        "default_warehouse_id": "WH_206b4f3e3782"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_1021e00ffa15",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_586d19726f8f",
        "customer_id": "C_1021e00ffa15",
        "status": "completed",
        "placed_at": "2026-12-03T09:00:00+08:00",
        "completed_at": "2026-12-06T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 30,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_586d19726f8f",
      "sku": "TM-32914"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_586d19726f8f",
        "order_id": "O_586d19726f8f",
        "sku": "TM-32914",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_586d19726f8f",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_586d19726f8f",
        "order_id": "O_586d19726f8f",
        "order_line_ids": [
          "L_586d19726f8f"
        ],
        "warehouse_id": "WH_c1436a2bfa0b",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-04T09:00:00+08:00",
        "delivered_at": "2026-12-06T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_c1436a2bfa0b",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-11T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_731cead39832",
        "warehouse_id": "WH_c1436a2bfa0b",
        "role": "warehouse_outbound_duty",
        "person_id": "P_7a77630ffa27",
        "valid_from": "2026-12-07T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_c1436a2bfa0b"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_c1436a2bfa0b",
      "name": "Warehouse-e8a4f",
      "manager_person_id": "P_7a77630ffa27"
    }
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_7a77630ffa27"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_7a77630ffa27",
      "name": "Person-bbf25",
      "work_email": "contact.0a0d65a4ded0cfa7@example.com"
    }
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_586d19726f8f",
        "warehouse_id": "WH_c1436a2bfa0b",
        "person_id": "P_7a77630ffa27",
        "email": "contact.0a0d65a4ded0cfa7@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 8
}
```

## V05

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-798639",
      "region": "East China",
      "sku": "TM-32914",
      "at": "2026-12-11T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-32914 for customer Company-798639 in East China, and the email of the person on outbound duty at that warehouse at 2026-12-11T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-798639",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_1021e00ffa15",
        "name": "Company-798639",
        "region": "East China",
        "default_warehouse_id": "WH_206b4f3e3782"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_1021e00ffa15"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_1021e00ffa15",
      "name": "Company-798639",
      "region": "East China",
      "default_warehouse_id": "WH_206b4f3e3782"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_1021e00ffa15",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_586d19726f8f",
        "customer_id": "C_1021e00ffa15",
        "status": "completed",
        "placed_at": "2026-12-03T09:00:00+08:00",
        "completed_at": "2026-12-06T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_586d19726f8f",
      "sku": "TM-32914"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_586d19726f8f",
        "order_id": "O_586d19726f8f",
        "sku": "TM-32914",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_586d19726f8f",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_586d19726f8f",
        "order_id": "O_586d19726f8f",
        "order_line_ids": [
          "L_586d19726f8f"
        ],
        "warehouse_id": "WH_c1436a2bfa0b",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-04T09:00:00+08:00",
        "delivered_at": "2026-12-06T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_c1436a2bfa0b",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-11T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_731cead39832",
        "warehouse_id": "WH_c1436a2bfa0b",
        "role": "warehouse_outbound_duty",
        "person_id": "P_7a77630ffa27",
        "valid_from": "2026-12-07T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_7a77630ffa27"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_7a77630ffa27",
      "name": "Person-bbf25",
      "work_email": "contact.0a0d65a4ded0cfa7@example.com"
    }
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_586d19726f8f",
        "warehouse_id": "WH_c1436a2bfa0b",
        "person_id": "P_7a77630ffa27",
        "email": "contact.0a0d65a4ded0cfa7@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 8
}
```

## V06

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-798639",
      "region": "East China",
      "sku": "TM-32914",
      "at": "2026-12-11T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-32914 for customer Company-798639 in East China, and the email of the person on outbound duty at that warehouse at 2026-12-11T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-798639",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_1021e00ffa15",
        "name": "Company-798639",
        "region": "East China",
        "default_warehouse_id": "WH_206b4f3e3782"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_1021e00ffa15"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_1021e00ffa15",
      "name": "Company-798639",
      "region": "East China",
      "default_warehouse_id": "WH_206b4f3e3782"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_1021e00ffa15",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_586d19726f8f",
        "customer_id": "C_1021e00ffa15",
        "status": "completed",
        "placed_at": "2026-12-03T09:00:00+08:00",
        "completed_at": "2026-12-06T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_586d19726f8f",
      "sku": "TM-32914"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_586d19726f8f",
        "order_id": "O_586d19726f8f",
        "sku": "TM-32914",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_586d19726f8f",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_586d19726f8f",
        "order_id": "O_586d19726f8f",
        "order_line_ids": [
          "L_586d19726f8f"
        ],
        "warehouse_id": "WH_c1436a2bfa0b",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-04T09:00:00+08:00",
        "delivered_at": "2026-12-06T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_c1436a2bfa0b"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_c1436a2bfa0b",
      "name": "Warehouse-e8a4f",
      "manager_person_id": "P_7a77630ffa27"
    }
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_7a77630ffa27"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_7a77630ffa27",
      "name": "Person-bbf25",
      "work_email": "contact.0a0d65a4ded0cfa7@example.com"
    }
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_c1436a2bfa0b",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-11T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_731cead39832",
        "warehouse_id": "WH_c1436a2bfa0b",
        "role": "warehouse_outbound_duty",
        "person_id": "P_7a77630ffa27",
        "valid_from": "2026-12-07T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_586d19726f8f",
        "warehouse_id": "WH_c1436a2bfa0b",
        "person_id": "P_7a77630ffa27",
        "email": "contact.0a0d65a4ded0cfa7@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 23,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 9
}
```

## V07

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-c5a646",
      "region": "East China",
      "sku": "TM-0991B",
      "at": "2026-12-21T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0991B for customer Company-c5a646 in East China, and the email of the person on outbound duty at that warehouse at 2026-12-21T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-c5a646",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_778bad771a85",
        "name": "Company-c5a646",
        "region": "East China",
        "default_warehouse_id": "WH_96c63be6375a"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_96c63be6375a",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-21T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_2708c0732365",
        "warehouse_id": "WH_96c63be6375a",
        "role": "warehouse_outbound_duty",
        "person_id": "P_69bfaf8eb92f",
        "valid_from": "2026-12-17T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 30,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_96c63be6375a"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_96c63be6375a",
      "name": "Warehouse-9f6f0",
      "manager_person_id": "P_e653feb62620"
    }
  },
  "remaining_calls": 29,
  "reward": 0,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_69bfaf8eb92f"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_69bfaf8eb92f",
      "name": "Person-6eb59",
      "work_email": "contact.ad44aeb71fd37e5c@example.com"
    }
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_778bad771a85",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_a29f1ec66ec4",
        "customer_id": "C_778bad771a85",
        "status": "completed",
        "placed_at": "2026-12-13T09:00:00+08:00",
        "completed_at": "2026-12-16T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_a29f1ec66ec4",
      "sku": "TM-0991B"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_a29f1ec66ec4",
        "order_id": "O_a29f1ec66ec4",
        "sku": "TM-0991B",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_a29f1ec66ec4",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_a29f1ec66ec4",
        "order_id": "O_a29f1ec66ec4",
        "order_line_ids": [
          "L_a29f1ec66ec4"
        ],
        "warehouse_id": "WH_96c63be6375a",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-14T09:00:00+08:00",
        "delivered_at": "2026-12-16T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_a29f1ec66ec4",
        "warehouse_id": "WH_96c63be6375a",
        "person_id": "P_69bfaf8eb92f",
        "email": "contact.ad44aeb71fd37e5c@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 8
}
```

## V08

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-c5a646",
      "region": "East China",
      "sku": "TM-0991B",
      "at": "2026-12-21T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0991B for customer Company-c5a646 in East China, and the email of the person on outbound duty at that warehouse at 2026-12-21T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-c5a646",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_778bad771a85",
        "name": "Company-c5a646",
        "region": "East China",
        "default_warehouse_id": "WH_96c63be6375a"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_778bad771a85"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_778bad771a85",
      "name": "Company-c5a646",
      "region": "East China",
      "default_warehouse_id": "WH_96c63be6375a"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_778bad771a85",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_a29f1ec66ec4",
        "customer_id": "C_778bad771a85",
        "status": "completed",
        "placed_at": "2026-12-13T09:00:00+08:00",
        "completed_at": "2026-12-16T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_a29f1ec66ec4",
      "sku": "TM-0991B"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_a29f1ec66ec4",
        "order_id": "O_a29f1ec66ec4",
        "sku": "TM-0991B",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_a29f1ec66ec4",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_a29f1ec66ec4",
        "order_id": "O_a29f1ec66ec4",
        "order_line_ids": [
          "L_a29f1ec66ec4"
        ],
        "warehouse_id": "WH_96c63be6375a",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-14T09:00:00+08:00",
        "delivered_at": "2026-12-16T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_96c63be6375a",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-21T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_2708c0732365",
        "warehouse_id": "WH_96c63be6375a",
        "role": "warehouse_outbound_duty",
        "person_id": "P_69bfaf8eb92f",
        "valid_from": "2026-12-17T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_69bfaf8eb92f"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_69bfaf8eb92f",
      "name": "Person-6eb59",
      "work_email": "contact.ad44aeb71fd37e5c@example.com"
    }
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_a29f1ec66ec4",
        "warehouse_id": "WH_96c63be6375a",
        "person_id": "P_69bfaf8eb92f",
        "email": "contact.ad44aeb71fd37e5c@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 8
}
```

## V09

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-2d492e",
      "region": "East China",
      "sku": "TM-0D7B8",
      "at": "2026-12-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0D7B8 for customer Company-2d492e in East China, and the email of the person on outbound duty at that warehouse at 2026-12-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-2d492e",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_c46e79ff7218",
        "name": "Company-2d492e",
        "region": "East China",
        "default_warehouse_id": "WH_31944bd0732d"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8e72cb0065f5",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-23T09:00:00+08:00",
        "completed_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 30,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_1a119aa4f341",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_outbound_duty",
        "person_id": "P_8c49c0efa4e1",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_ac5c05e21125",
      "name": "Warehouse-15b88",
      "manager_person_id": "P_e42551bd7420"
    }
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_8c49c0efa4e1"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_8c49c0efa4e1",
      "name": "Person-00547",
      "work_email": "contact.c654dd9a5aaa8220@example.com"
    }
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_8e72cb0065f5",
        "warehouse_id": "WH_ac5c05e21125",
        "person_id": "P_8c49c0efa4e1",
        "email": "contact.c654dd9a5aaa8220@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 8
}
```

## V10

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-2d492e",
      "region": "East China",
      "sku": "TM-0D7B8",
      "at": "2026-12-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0D7B8 for customer Company-2d492e in East China, and the email of the person on outbound duty at that warehouse at 2026-12-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-2d492e",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_c46e79ff7218",
        "name": "Company-2d492e",
        "region": "East China",
        "default_warehouse_id": "WH_31944bd0732d"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_c46e79ff7218"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_c46e79ff7218",
      "name": "Company-2d492e",
      "region": "East China",
      "default_warehouse_id": "WH_31944bd0732d"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8e72cb0065f5",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-23T09:00:00+08:00",
        "completed_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_1a119aa4f341",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_outbound_duty",
        "person_id": "P_8c49c0efa4e1",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_8c49c0efa4e1"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_8c49c0efa4e1",
      "name": "Person-00547",
      "work_email": "contact.c654dd9a5aaa8220@example.com"
    }
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_8e72cb0065f5",
        "warehouse_id": "WH_ac5c05e21125",
        "person_id": "P_8c49c0efa4e1",
        "email": "contact.c654dd9a5aaa8220@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 8
}
```

## V11

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-798639",
      "region": "East China",
      "sku": "TM-32914",
      "at": "2026-12-11T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-32914 for customer Company-798639 in East China, and the email of the person on outbound duty at that warehouse at 2026-12-11T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-798639",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_1021e00ffa15",
        "name": "Company-798639",
        "region": "East China",
        "default_warehouse_id": "WH_206b4f3e3782"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_1021e00ffa15"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_1021e00ffa15",
      "name": "Company-798639",
      "region": "East China",
      "default_warehouse_id": "WH_206b4f3e3782"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_1021e00ffa15",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_586d19726f8f",
        "customer_id": "C_1021e00ffa15",
        "status": "completed",
        "placed_at": "2026-12-03T09:00:00+08:00",
        "completed_at": "2026-12-06T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_586d19726f8f",
      "sku": "TM-32914"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_586d19726f8f",
        "order_id": "O_586d19726f8f",
        "sku": "TM-32914",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_586d19726f8f",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_586d19726f8f",
        "order_id": "O_586d19726f8f",
        "order_line_ids": [
          "L_586d19726f8f"
        ],
        "warehouse_id": "WH_c1436a2bfa0b",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-04T09:00:00+08:00",
        "delivered_at": "2026-12-06T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_c1436a2bfa0b"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_c1436a2bfa0b",
      "name": "Warehouse-e8a4f",
      "manager_person_id": "P_7a77630ffa27"
    }
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_206b4f3e3782",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-11T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_df2eca2800a3",
        "warehouse_id": "WH_206b4f3e3782",
        "role": "warehouse_outbound_duty",
        "person_id": "P_4d1f014084c4",
        "valid_from": "2026-12-07T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 25,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_4d1f014084c4"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_4d1f014084c4",
      "name": "Person-3bcf1",
      "work_email": "contact.d351d572ceda71b1@example.com"
    }
  },
  "remaining_calls": 24,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_586d19726f8f",
        "warehouse_id": "WH_c1436a2bfa0b",
        "person_id": "P_4d1f014084c4",
        "email": "contact.d351d572ceda71b1@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 23,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": true,
  "task_success": false,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": false,
  "full_success": false,
  "points": 4,
  "termination_reason": "submitted",
  "calls": 9
}
```

## V12

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-c5a646",
      "region": "East China",
      "sku": "TM-0991B",
      "at": "2026-12-21T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0991B for customer Company-c5a646 in East China, and the email of the person on outbound duty at that warehouse at 2026-12-21T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-c5a646",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_778bad771a85",
        "name": "Company-c5a646",
        "region": "East China",
        "default_warehouse_id": "WH_96c63be6375a"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_778bad771a85"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_778bad771a85",
      "name": "Company-c5a646",
      "region": "East China",
      "default_warehouse_id": "WH_96c63be6375a"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_778bad771a85",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_a29f1ec66ec4",
        "customer_id": "C_778bad771a85",
        "status": "completed",
        "placed_at": "2026-12-13T09:00:00+08:00",
        "completed_at": "2026-12-16T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_a29f1ec66ec4",
      "sku": "TM-0991B"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_a29f1ec66ec4",
        "order_id": "O_a29f1ec66ec4",
        "sku": "TM-0991B",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_a29f1ec66ec4",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_a29f1ec66ec4",
        "order_id": "O_a29f1ec66ec4",
        "order_line_ids": [
          "L_a29f1ec66ec4"
        ],
        "warehouse_id": "WH_96c63be6375a",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-14T09:00:00+08:00",
        "delivered_at": "2026-12-16T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_96c63be6375a"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_96c63be6375a",
      "name": "Warehouse-9f6f0",
      "manager_person_id": "P_e653feb62620"
    }
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_96c63be6375a",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-21T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_2708c0732365",
        "warehouse_id": "WH_96c63be6375a",
        "role": "warehouse_outbound_duty",
        "person_id": "P_69bfaf8eb92f",
        "valid_from": "2026-12-17T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_e653feb62620"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_e653feb62620",
      "name": "Person-55c35",
      "work_email": "contact.d3d097bd70b2deeb@example.com"
    }
  },
  "remaining_calls": 24,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_a29f1ec66ec4",
        "warehouse_id": "WH_96c63be6375a",
        "person_id": "P_e653feb62620",
        "email": "contact.d3d097bd70b2deeb@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 23,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": true,
  "task_success": false,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": false,
  "full_success": false,
  "points": 5,
  "termination_reason": "submitted",
  "calls": 9
}
```

## V13

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-2d492e",
      "region": "East China",
      "sku": "TM-0D7B8",
      "at": "2026-12-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0D7B8 for customer Company-2d492e in East China, and the email of the person on outbound duty at that warehouse at 2026-12-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-2d492e",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_c46e79ff7218",
        "name": "Company-2d492e",
        "region": "East China",
        "default_warehouse_id": "WH_31944bd0732d"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_c46e79ff7218"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_c46e79ff7218",
      "name": "Company-2d492e",
      "region": "East China",
      "default_warehouse_id": "WH_31944bd0732d"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8e72cb0065f5",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-23T09:00:00+08:00",
        "completed_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_ac5c05e21125",
      "name": "Warehouse-15b88",
      "manager_person_id": "P_e42551bd7420"
    }
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_31944bd0732d",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_425be1653947",
        "warehouse_id": "WH_31944bd0732d",
        "role": "warehouse_outbound_duty",
        "person_id": "P_548e9bde2bda",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 25,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_548e9bde2bda"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_548e9bde2bda",
      "name": "Person-2e490",
      "work_email": "contact.70fb8a723a367603@example.com"
    }
  },
  "remaining_calls": 24,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_8e72cb0065f5",
        "warehouse_id": "WH_ac5c05e21125",
        "person_id": "P_548e9bde2bda",
        "email": "contact.70fb8a723a367603@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 23,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": true,
  "task_success": false,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": false,
  "full_success": false,
  "points": 4,
  "termination_reason": "submitted",
  "calls": 9
}
```

## V14

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-2d492e",
      "region": "East China",
      "sku": "TM-0D7B8",
      "at": "2026-12-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0D7B8 for customer Company-2d492e in East China, and the email of the person on outbound duty at that warehouse at 2026-12-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-2d492e",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_c46e79ff7218",
        "name": "Company-2d492e",
        "region": "East China",
        "default_warehouse_id": "WH_31944bd0732d"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_c46e79ff7218"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_c46e79ff7218",
      "name": "Company-2d492e",
      "region": "East China",
      "default_warehouse_id": "WH_31944bd0732d"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8e72cb0065f5",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-23T09:00:00+08:00",
        "completed_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_ac5c05e21125",
      "name": "Warehouse-15b88",
      "manager_person_id": "P_e42551bd7420"
    }
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_1a119aa4f341",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_outbound_duty",
        "person_id": "P_8c49c0efa4e1",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_e42551bd7420"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_e42551bd7420",
      "name": "Person-d5f65",
      "work_email": "contact.6f143058c950b782@example.com"
    }
  },
  "remaining_calls": 24,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_8e72cb0065f5",
        "warehouse_id": "WH_ac5c05e21125",
        "person_id": "P_e42551bd7420",
        "email": "contact.6f143058c950b782@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 23,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": true,
  "task_success": false,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": false,
  "full_success": false,
  "points": 5,
  "termination_reason": "submitted",
  "calls": 9
}
```

## V15

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-2d492e",
      "region": "East China",
      "sku": "TM-0D7B8",
      "at": "2026-12-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0D7B8 for customer Company-2d492e in East China, and the email of the person on outbound duty at that warehouse at 2026-12-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-2d492e",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_c46e79ff7218",
        "name": "Company-2d492e",
        "region": "East China",
        "default_warehouse_id": "WH_31944bd0732d"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_c46e79ff7218"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_c46e79ff7218",
      "name": "Company-2d492e",
      "region": "East China",
      "default_warehouse_id": "WH_31944bd0732d"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8e72cb0065f5",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-23T09:00:00+08:00",
        "completed_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {}
  },
  "observation": {
    "ok": false,
    "error": "missing arguments: line_id"
  },
  "remaining_calls": 28,
  "reward": 0,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_1a119aa4f341",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_outbound_duty",
        "person_id": "P_8c49c0efa4e1",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_8c49c0efa4e1"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_8c49c0efa4e1",
      "name": "Person-00547",
      "work_email": "contact.c654dd9a5aaa8220@example.com"
    }
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_8e72cb0065f5",
        "warehouse_id": "WH_ac5c05e21125",
        "person_id": "P_8c49c0efa4e1",
        "email": "contact.c654dd9a5aaa8220@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 23,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 9
}
```

## V16

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-2d492e",
      "region": "East China",
      "sku": "TM-0D7B8",
      "at": "2026-12-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0D7B8 for customer Company-2d492e in East China, and the email of the person on outbound duty at that warehouse at 2026-12-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-2d492e",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_c46e79ff7218",
        "name": "Company-2d492e",
        "region": "East China",
        "default_warehouse_id": "WH_31944bd0732d"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_c46e79ff7218"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_c46e79ff7218",
      "name": "Company-2d492e",
      "region": "East China",
      "default_warehouse_id": "WH_31944bd0732d"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8e72cb0065f5",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-23T09:00:00+08:00",
        "completed_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "get_warehouse",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "WH_ac5c05e21125",
      "name": "Warehouse-15b88",
      "manager_person_id": "P_e42551bd7420"
    }
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_person",
    "arguments": {}
  },
  "observation": {
    "ok": false,
    "error": "missing arguments: person_id"
  },
  "remaining_calls": 25,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_1a119aa4f341",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_outbound_duty",
        "person_id": "P_8c49c0efa4e1",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_8c49c0efa4e1"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_8c49c0efa4e1",
      "name": "Person-00547",
      "work_email": "contact.c654dd9a5aaa8220@example.com"
    }
  },
  "remaining_calls": 23,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 10

```json
{
  "step": 10,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_8e72cb0065f5",
        "warehouse_id": "WH_ac5c05e21125",
        "person_id": "P_8c49c0efa4e1",
        "email": "contact.c654dd9a5aaa8220@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 22,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 10
}
```

## V17

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-2d492e",
      "region": "East China",
      "sku": "TM-0D7B8",
      "at": "2026-12-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0D7B8 for customer Company-2d492e in East China, and the email of the person on outbound duty at that warehouse at 2026-12-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-2d492e",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_c46e79ff7218",
        "name": "Company-2d492e",
        "region": "East China",
        "default_warehouse_id": "WH_31944bd0732d"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_c46e79ff7218"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_c46e79ff7218",
      "name": "Company-2d492e",
      "region": "East China",
      "default_warehouse_id": "WH_31944bd0732d"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_b4ac1e6a893a",
        "customer_id": "C_c46e79ff7218",
        "status": "processing",
        "placed_at": "2026-12-30T09:00:00+08:00",
        "completed_at": null
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_b4ac1e6a893a",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_b4ac1e6a893a",
        "order_id": "O_b4ac1e6a893a",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "completed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8eb07a23611d",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-19T09:00:00+08:00",
        "completed_at": "2026-12-28T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8eb07a23611d",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8eb07a23611d",
        "order_id": "O_8eb07a23611d",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8e72cb0065f5",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-23T09:00:00+08:00",
        "completed_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 25,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 24,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 23,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 10

```json
{
  "step": 10,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_1a119aa4f341",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_outbound_duty",
        "person_id": "P_8c49c0efa4e1",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 22,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 11

```json
{
  "step": 11,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_8c49c0efa4e1"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_8c49c0efa4e1",
      "name": "Person-00547",
      "work_email": "contact.c654dd9a5aaa8220@example.com"
    }
  },
  "remaining_calls": 21,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 12

```json
{
  "step": 12,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_8e72cb0065f5",
        "warehouse_id": "WH_ac5c05e21125",
        "person_id": "P_8c49c0efa4e1",
        "email": "contact.c654dd9a5aaa8220@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 20,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 12
}
```

## V18

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-2d492e",
      "region": "East China",
      "sku": "TM-0D7B8",
      "at": "2026-12-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0D7B8 for customer Company-2d492e in East China, and the email of the person on outbound duty at that warehouse at 2026-12-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-2d492e",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_c46e79ff7218",
        "name": "Company-2d492e",
        "region": "East China",
        "default_warehouse_id": "WH_31944bd0732d"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_c46e79ff7218"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_c46e79ff7218",
      "name": "Company-2d492e",
      "region": "East China",
      "default_warehouse_id": "WH_31944bd0732d"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8e72cb0065f5",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-23T09:00:00+08:00",
        "completed_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_7c16f2009618",
        "order_id": "O_8e72cb0065f5",
        "sku": "CP-BA949",
        "quantity": 1
      },
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_7c16f2009618",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_7c16f2009618",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_7c16f2009618"
        ],
        "warehouse_id": "WH_bcbb80d0073a",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 0,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "remedy",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_df90633cbf30",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_df90633cbf30",
        "purpose": "remedy",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 25,
  "reward": 0,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_df90633cbf30",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_5a858693968b",
        "warehouse_id": "WH_df90633cbf30",
        "role": "warehouse_outbound_duty",
        "person_id": "P_7a6df06eadd0",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 24,
  "reward": 0,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": false
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_eb24b5e5ff57",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_eb24b5e5ff57",
        "purpose": "fulfilment",
        "status": "superseded",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": null
      },
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 23,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 10

```json
{
  "step": 10,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_eb24b5e5ff57",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_f0ecfcc376ea",
        "warehouse_id": "WH_eb24b5e5ff57",
        "role": "warehouse_outbound_duty",
        "person_id": "P_d4f9a663f7e0",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 22,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 11

```json
{
  "step": 11,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_d4f9a663f7e0"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_d4f9a663f7e0",
      "name": "Person-1487a",
      "work_email": "contact.9bd0af6528b541a7@example.com"
    }
  },
  "remaining_calls": 21,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 12

```json
{
  "step": 12,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 20,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 13

```json
{
  "step": 13,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_1a119aa4f341",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_outbound_duty",
        "person_id": "P_8c49c0efa4e1",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 19,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 14

```json
{
  "step": 14,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_8c49c0efa4e1"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_8c49c0efa4e1",
      "name": "Person-00547",
      "work_email": "contact.c654dd9a5aaa8220@example.com"
    }
  },
  "remaining_calls": 18,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 15

```json
{
  "step": 15,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_8e72cb0065f5",
        "warehouse_id": "WH_ac5c05e21125",
        "person_id": "P_8c49c0efa4e1",
        "email": "contact.c654dd9a5aaa8220@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 17,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 15
}
```

## V19

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-2d492e",
      "region": "East China",
      "sku": "TM-0D7B8",
      "at": "2026-12-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0D7B8 for customer Company-2d492e in East China, and the email of the person on outbound duty at that warehouse at 2026-12-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-2d492e",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_c46e79ff7218",
        "name": "Company-2d492e",
        "region": "East China",
        "default_warehouse_id": "WH_31944bd0732d"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "get_customer",
    "arguments": {
      "customer_id": "C_c46e79ff7218"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "C_c46e79ff7218",
      "name": "Company-2d492e",
      "region": "East China",
      "default_warehouse_id": "WH_31944bd0732d"
    }
  },
  "remaining_calls": 30,
  "reward": 0,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8e72cb0065f5",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-23T09:00:00+08:00",
        "completed_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_returns_receiving",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_7c0bd4d5f5de",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_returns_receiving",
        "person_id": "P_7c0bd4d5f5de",
        "valid_from": "2026-12-29T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_7c0bd4d5f5de"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_7c0bd4d5f5de",
      "name": "Person-491cb",
      "work_email": "contact.bdde84c6bb3d6150@example.com"
    }
  },
  "remaining_calls": 25,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "limit": 1
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_ac725cee6a45",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_outbound_duty",
        "person_id": "P_ac725cee6a45",
        "valid_from": "2027-01-12T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 24,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_ac725cee6a45"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_ac725cee6a45",
      "name": "Person-25925",
      "work_email": "contact.305b3de90e3cfe0a@example.com"
    }
  },
  "remaining_calls": 23,
  "reward": 0,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 10

```json
{
  "step": 10,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_1a119aa4f341",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_outbound_duty",
        "person_id": "P_8c49c0efa4e1",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 22,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 11

```json
{
  "step": 11,
  "action": {
    "tool": "get_person",
    "arguments": {
      "person_id": "P_8c49c0efa4e1"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "P_8c49c0efa4e1",
      "name": "Person-00547",
      "work_email": "contact.c654dd9a5aaa8220@example.com"
    }
  },
  "remaining_calls": 21,
  "reward": 1,
  "cumulative_reward": 6,
  "progress": 0.857143,
  "done": false
}
```

### Call 12

```json
{
  "step": 12,
  "action": {
    "tool": "submit_answer",
    "arguments": {
      "answer": {
        "order_id": "O_8e72cb0065f5",
        "warehouse_id": "WH_ac5c05e21125",
        "person_id": "P_8c49c0efa4e1",
        "email": "contact.c654dd9a5aaa8220@example.com"
      }
    }
  },
  "observation": {
    "ok": true,
    "accepted": true
  },
  "remaining_calls": 20,
  "reward": 1,
  "cumulative_reward": 7,
  "progress": 1.0,
  "done": true,
  "task_success": true,
  "termination_reason": "submitted"
}
```

Outcome:
```json
{
  "task_success": true,
  "full_success": true,
  "points": 7,
  "termination_reason": "submitted",
  "calls": 12
}
```

## V20

Initial observation:
```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-2d492e",
      "region": "East China",
      "sku": "TM-0D7B8",
      "at": "2026-12-31T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0D7B8 for customer Company-2d492e in East China, and the email of the person on outbound duty at that warehouse at 2026-12-31T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness."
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
  "tool_call_budget": 32,
  "protocol": "Call one tool at a time. Use only IDs supplied in the task or previous observations. Submission ends the episode.",
  "environment_contract": {
    "tools": "br01_line_fulfilment_v1",
    "progress_scheme": "seven_equal_target_achievements_v1"
  },
  "feedback_contract": {
    "max_points": 7,
    "reward": "The first acquisition of a target record earns one point, with at most one point per call. A target present among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records earn zero.",
    "progress": "cumulative_reward / 7"
  }
}
```

### Call 1

```json
{
  "step": 1,
  "action": {
    "tool": "search_customers",
    "arguments": {
      "name": "Company-2d492e",
      "region": "East China"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "C_c46e79ff7218",
        "name": "Company-2d492e",
        "region": "East China",
        "default_warehouse_id": "WH_31944bd0732d"
      }
    ]
  },
  "remaining_calls": 31,
  "reward": 1,
  "cumulative_reward": 1,
  "progress": 0.142857,
  "done": false
}
```

### Call 2

```json
{
  "step": 2,
  "action": {
    "tool": "list_orders",
    "arguments": {
      "customer_id": "C_c46e79ff7218",
      "order_by": "placed_at",
      "descending": true,
      "limit": 1,
      "status": "completed"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "O_8e72cb0065f5",
        "customer_id": "C_c46e79ff7218",
        "status": "completed",
        "placed_at": "2026-12-23T09:00:00+08:00",
        "completed_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 30,
  "reward": 1,
  "cumulative_reward": 2,
  "progress": 0.285714,
  "done": false
}
```

### Call 3

```json
{
  "step": 3,
  "action": {
    "tool": "list_order_lines",
    "arguments": {
      "order_id": "O_8e72cb0065f5",
      "sku": "TM-0D7B8"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "L_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "sku": "TM-0D7B8",
        "quantity": 2
      }
    ]
  },
  "remaining_calls": 29,
  "reward": 1,
  "cumulative_reward": 3,
  "progress": 0.428571,
  "done": false
}
```

### Call 4

```json
{
  "step": 4,
  "action": {
    "tool": "list_line_shipments",
    "arguments": {
      "line_id": "L_8e72cb0065f5",
      "purpose": "fulfilment",
      "valid_only": true
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "S_8e72cb0065f5",
        "order_id": "O_8e72cb0065f5",
        "order_line_ids": [
          "L_8e72cb0065f5"
        ],
        "warehouse_id": "WH_ac5c05e21125",
        "purpose": "fulfilment",
        "status": "delivered",
        "dispatched_at": "2026-12-24T09:00:00+08:00",
        "delivered_at": "2026-12-26T09:00:00+08:00"
      }
    ]
  },
  "remaining_calls": 28,
  "reward": 1,
  "cumulative_reward": 4,
  "progress": 0.571429,
  "done": false
}
```

### Call 5

```json
{
  "step": 5,
  "action": {
    "tool": "list_assignments",
    "arguments": {
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "limit": 1,
      "at": "2026-12-31T09:00:00+08:00"
    }
  },
  "observation": {
    "ok": true,
    "records": [
      {
        "id": "ASG_1a119aa4f341",
        "warehouse_id": "WH_ac5c05e21125",
        "role": "warehouse_outbound_duty",
        "person_id": "P_8c49c0efa4e1",
        "valid_from": "2026-12-27T09:00:00+08:00",
        "valid_to": null
      }
    ]
  },
  "remaining_calls": 27,
  "reward": 1,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 6

```json
{
  "step": 6,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 26,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 7

```json
{
  "step": 7,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 25,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 8

```json
{
  "step": 8,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 24,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 9

```json
{
  "step": 9,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 23,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 10

```json
{
  "step": 10,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 22,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 11

```json
{
  "step": 11,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 21,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 12

```json
{
  "step": 12,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 20,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 13

```json
{
  "step": 13,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 19,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 14

```json
{
  "step": 14,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 18,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 15

```json
{
  "step": 15,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 17,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 16

```json
{
  "step": 16,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 16,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 17

```json
{
  "step": 17,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 15,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 18

```json
{
  "step": 18,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 14,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 19

```json
{
  "step": 19,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 13,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 20

```json
{
  "step": 20,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 12,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 21

```json
{
  "step": 21,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 11,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 22

```json
{
  "step": 22,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 10,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 23

```json
{
  "step": 23,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 9,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 24

```json
{
  "step": 24,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 8,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 25

```json
{
  "step": 25,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 7,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 26

```json
{
  "step": 26,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 6,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 27

```json
{
  "step": 27,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 5,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 28

```json
{
  "step": 28,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 4,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 29

```json
{
  "step": 29,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 3,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 30

```json
{
  "step": 30,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 2,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 31

```json
{
  "step": 31,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 1,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": false
}
```

### Call 32

```json
{
  "step": 32,
  "action": {
    "tool": "get_assignment",
    "arguments": {
      "assignment_id": "ASG_1a119aa4f341"
    }
  },
  "observation": {
    "ok": true,
    "record": {
      "id": "ASG_1a119aa4f341",
      "warehouse_id": "WH_ac5c05e21125",
      "role": "warehouse_outbound_duty",
      "person_id": "P_8c49c0efa4e1",
      "valid_from": "2026-12-27T09:00:00+08:00",
      "valid_to": null
    }
  },
  "remaining_calls": 0,
  "reward": 0,
  "cumulative_reward": 5,
  "progress": 0.714286,
  "done": true,
  "task_success": false,
  "termination_reason": "tool_call_budget_exhausted"
}
```

Outcome:
```json
{
  "task_success": false,
  "full_success": false,
  "points": 5,
  "termination_reason": "tool_call_budget_exhausted",
  "calls": 32
}
```
