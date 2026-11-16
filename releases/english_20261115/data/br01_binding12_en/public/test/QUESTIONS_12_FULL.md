# BR01 NF01–NF12: public questions

This file lists all questions for author review. Each model request receives only the current question and available tools. Answers, reference paths and process scores are withheld.

## NF01

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-a208bb",
      "region": "East China",
      "sku": "TM-E7EEB",
      "at": "2027-05-30T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-E7EEB for customer Company-a208bb in East China, and the email of the person on outbound duty at that warehouse at 2027-05-30T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_16f7cbcfd96c",
            "name": "Company-a208bb",
            "region": "East China",
            "default_warehouse_id": "WH_e37f7ded5bca"
          }
        }
      ],
      "additional_records": [
        {
          "table": "people",
          "record": {
            "id": "P_09c87158598d",
            "name": "Person-851c2",
            "work_email": "contact.d5983256b50231f7@example.com"
          }
        },
        {
          "table": "warehouses",
          "record": {
            "id": "WH_e37f7ded5bca",
            "name": "Warehouse-66abe",
            "manager_person_id": "P_09c87158598d"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_99d5a3a3e01e",
            "warehouse_id": "WH_e37f7ded5bca",
            "role": "warehouse_outbound_duty",
            "person_id": "P_09c87158598d",
            "valid_from": "2027-05-26T09:00:00+08:00",
            "valid_to": null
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

## NF02

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-979c79",
      "region": "East China",
      "sku": "TM-F70DD",
      "at": "2027-06-02T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-F70DD for customer Company-979c79 in East China, and the email of the person on outbound duty at that warehouse at 2027-06-02T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_80fbf74ae884",
            "name": "Company-979c79",
            "region": "East China",
            "default_warehouse_id": "WH_41730a9968bf"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_83ad7a935772",
            "customer_id": "C_80fbf74ae884",
            "status": "completed",
            "placed_at": "2027-05-25T09:00:00+08:00",
            "completed_at": "2027-05-28T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "warehouses",
          "record": {
            "id": "WH_08d8dc73df1b",
            "name": "Warehouse-dcac9",
            "manager_person_id": "P_3180cba1749f"
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_3180cba1749f",
            "name": "Person-8b0d8",
            "work_email": "contact.43802f6e3ea706f3@example.com"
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

## NF03

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-366c76",
      "region": "East China",
      "sku": "TM-CF013",
      "at": "2027-06-05T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-CF013 for customer Company-366c76 in East China, and the email of the person on outbound duty at that warehouse at 2027-06-05T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_89d55142b651",
            "name": "Company-366c76",
            "region": "East China",
            "default_warehouse_id": "WH_d4ece3717a06"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_0dc101111edc",
            "customer_id": "C_89d55142b651",
            "status": "completed",
            "placed_at": "2027-05-28T09:00:00+08:00",
            "completed_at": "2027-05-31T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "people",
          "record": {
            "id": "P_168fedad3ded",
            "name": "Person-b2dd3",
            "work_email": "contact.c6f2fef0f419e0ec@example.com"
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_6b52fdb12b99",
            "order_id": "O_0dc101111edc",
            "order_line_ids": [
              "L_6b52fdb12b99"
            ],
            "warehouse_id": "WH_c52501b8a36c",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-05-29T09:00:00+08:00",
            "delivered_at": "2027-05-31T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_6b52fdb12b99",
            "order_id": "O_0dc101111edc",
            "sku": "CP-BD313",
            "quantity": 1
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_8bb3c29e28b4",
            "warehouse_id": "WH_c52501b8a36c",
            "role": "warehouse_outbound_duty",
            "person_id": "P_168fedad3ded",
            "valid_from": "2027-06-01T09:00:00+08:00",
            "valid_to": null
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

## NF04

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-5ddf78",
      "region": "East China",
      "sku": "TM-9E2FB",
      "at": "2027-06-08T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-9E2FB for customer Company-5ddf78 in East China, and the email of the person on outbound duty at that warehouse at 2027-06-08T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_0dc645b548f0",
            "name": "Company-5ddf78",
            "region": "East China",
            "default_warehouse_id": "WH_8a9790629d05"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_9f7a9f7f9a4c",
            "customer_id": "C_0dc645b548f0",
            "status": "completed",
            "placed_at": "2027-05-31T09:00:00+08:00",
            "completed_at": "2027-06-03T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "orders",
          "record": {
            "id": "O_2a04f8179566",
            "customer_id": "C_0dc645b548f0",
            "status": "completed",
            "placed_at": "2027-05-27T09:00:00+08:00",
            "completed_at": "2027-06-05T09:00:00+08:00"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_9cd07d50c0c4",
            "warehouse_id": "WH_bb13e0c193d0",
            "role": "warehouse_outbound_duty",
            "person_id": "P_19cfe5f4ee3d",
            "valid_from": "2027-06-04T09:00:00+08:00",
            "valid_to": null
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_19cfe5f4ee3d",
            "name": "Person-c7abc",
            "work_email": "contact.e11c498489a2f7c7@example.com"
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_2a04f8179566",
            "order_id": "O_2a04f8179566",
            "order_line_ids": [
              "L_2a04f8179566"
            ],
            "warehouse_id": "WH_bb13e0c193d0",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-06-01T09:00:00+08:00",
            "delivered_at": "2027-06-03T09:00:00+08:00"
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_2a04f8179566",
            "order_id": "O_2a04f8179566",
            "sku": "TM-9E2FB",
            "quantity": 2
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

## NF05

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-f2c3a6",
      "region": "East China",
      "sku": "TM-A97C2",
      "at": "2027-06-11T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-A97C2 for customer Company-f2c3a6 in East China, and the email of the person on outbound duty at that warehouse at 2027-06-11T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_61927c60ed68",
            "name": "Company-f2c3a6",
            "region": "East China",
            "default_warehouse_id": "WH_73310b036271"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_dc80b2fb5824",
            "customer_id": "C_61927c60ed68",
            "status": "completed",
            "placed_at": "2027-06-03T09:00:00+08:00",
            "completed_at": "2027-06-06T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "assignments",
          "record": {
            "id": "ASG_014c2390bba4",
            "warehouse_id": "WH_73310b036271",
            "role": "warehouse_outbound_duty",
            "person_id": "P_a82e61b0bf3e",
            "valid_from": "2027-06-07T09:00:00+08:00",
            "valid_to": null
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_a82e61b0bf3e",
            "name": "Person-98697",
            "work_email": "contact.b5b4487055bdb027@example.com"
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

## NF06

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-17bbde",
      "region": "East China",
      "sku": "TM-D08E4",
      "at": "2027-06-14T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-D08E4 for customer Company-17bbde in East China, and the email of the person on outbound duty at that warehouse at 2027-06-14T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_70a643c46a49",
            "name": "Company-17bbde",
            "region": "East China",
            "default_warehouse_id": "WH_ca1efc8d1968"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_3eb16a786cb5",
            "customer_id": "C_70a643c46a49",
            "status": "completed",
            "placed_at": "2027-06-06T09:00:00+08:00",
            "completed_at": "2027-06-09T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "people",
          "record": {
            "id": "P_8ea5e9118e59",
            "name": "Person-2db92",
            "work_email": "contact.2eba43e34e03ea7f@example.com"
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_90aeb27c8343",
            "name": "Person-6e39b",
            "work_email": "contact.a10240ecbd3d24ab@example.com"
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

## NF07

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-309c8c",
      "region": "East China",
      "sku": "TM-18618",
      "at": "2027-06-17T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-18618 for customer Company-309c8c in East China, and the email of the person on outbound duty at that warehouse at 2027-06-17T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_476193954505",
            "name": "Company-309c8c",
            "region": "East China",
            "default_warehouse_id": "WH_77f450f13d6f"
          }
        }
      ],
      "additional_records": [
        {
          "table": "warehouses",
          "record": {
            "id": "WH_77f450f13d6f",
            "name": "Warehouse-cf0e4",
            "manager_person_id": "P_b6dc972854f6"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_34eed2f34661",
            "warehouse_id": "WH_77f450f13d6f",
            "role": "warehouse_outbound_duty",
            "person_id": "P_b6dc972854f6",
            "valid_from": "2027-06-13T09:00:00+08:00",
            "valid_to": null
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_43e8b5dcc1df",
            "name": "Person-8760e",
            "work_email": "contact.fc311aa9ae715a51@example.com"
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_b6dc972854f6",
            "name": "Person-7136a",
            "work_email": "contact.d9add37d597d98f4@example.com"
          }
        },
        {
          "table": "warehouses",
          "record": {
            "id": "WH_18e3fc1c1742",
            "name": "Warehouse-2e747",
            "manager_person_id": "P_43e8b5dcc1df"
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

## NF08

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-5e2038",
      "region": "East China",
      "sku": "TM-0B7D3",
      "at": "2027-06-20T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0B7D3 for customer Company-5e2038 in East China, and the email of the person on outbound duty at that warehouse at 2027-06-20T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_fe89c18ab116",
            "name": "Company-5e2038",
            "region": "East China",
            "default_warehouse_id": "WH_3a07e34e7cfc"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_f615a4ad1e76",
            "customer_id": "C_fe89c18ab116",
            "status": "completed",
            "placed_at": "2027-06-12T09:00:00+08:00",
            "completed_at": "2027-06-15T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "people",
          "record": {
            "id": "P_b9f6a96dc85f",
            "name": "Person-8e379",
            "work_email": "contact.4227d0e8c39d5ca6@example.com"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_2d131694e92b",
            "customer_id": "C_fe89c18ab116",
            "status": "completed",
            "placed_at": "2027-06-08T09:00:00+08:00",
            "completed_at": "2027-06-17T09:00:00+08:00"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_90ac5bdee286",
            "warehouse_id": "WH_fab385610a1d",
            "role": "warehouse_outbound_duty",
            "person_id": "P_b664180c11c4",
            "valid_from": "2027-06-16T09:00:00+08:00",
            "valid_to": null
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_b4f3fa62d562",
            "order_id": "O_f615a4ad1e76",
            "order_line_ids": [
              "L_b4f3fa62d562"
            ],
            "warehouse_id": "WH_cfe52dbb6110",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-06-13T09:00:00+08:00",
            "delivered_at": "2027-06-15T09:00:00+08:00"
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_2d131694e92b",
            "order_id": "O_2d131694e92b",
            "order_line_ids": [
              "L_2d131694e92b"
            ],
            "warehouse_id": "WH_fab385610a1d",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-06-13T09:00:00+08:00",
            "delivered_at": "2027-06-15T09:00:00+08:00"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_407f352e6e90",
            "warehouse_id": "WH_cfe52dbb6110",
            "role": "warehouse_outbound_duty",
            "person_id": "P_b9f6a96dc85f",
            "valid_from": "2027-06-16T09:00:00+08:00",
            "valid_to": null
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_b4f3fa62d562",
            "order_id": "O_f615a4ad1e76",
            "sku": "CP-39B40",
            "quantity": 1
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_2d131694e92b",
            "order_id": "O_2d131694e92b",
            "sku": "TM-0B7D3",
            "quantity": 2
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_b664180c11c4",
            "name": "Person-cd31f",
            "work_email": "contact.8b167aa53fc8de3e@example.com"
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

## NF09

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-17bbde",
      "region": "East China",
      "sku": "TM-D08E4",
      "at": "2027-06-14T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-D08E4 for customer Company-17bbde in East China, and the email of the person on outbound duty at that warehouse at 2027-06-14T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_70a643c46a49",
            "name": "Company-17bbde",
            "region": "East China",
            "default_warehouse_id": "WH_ca1efc8d1968"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_3eb16a786cb5",
            "customer_id": "C_70a643c46a49",
            "status": "completed",
            "placed_at": "2027-06-06T09:00:00+08:00",
            "completed_at": "2027-06-09T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "people",
          "record": {
            "id": "P_8ea5e9118e59",
            "name": "Person-2db92",
            "work_email": "contact.2eba43e34e03ea7f@example.com"
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_90aeb27c8343",
            "name": "Person-6e39b",
            "work_email": "contact.a10240ecbd3d24ab@example.com"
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

## NF10

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-a208bb",
      "region": "East China",
      "sku": "TM-E7EEB",
      "at": "2027-05-30T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-E7EEB for customer Company-a208bb in East China, and the email of the person on outbound duty at that warehouse at 2027-05-30T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_16f7cbcfd96c",
            "name": "Company-a208bb",
            "region": "East China",
            "default_warehouse_id": "WH_e37f7ded5bca"
          }
        }
      ],
      "additional_records": [
        {
          "table": "people",
          "record": {
            "id": "P_09c87158598d",
            "name": "Person-851c2",
            "work_email": "contact.d5983256b50231f7@example.com"
          }
        },
        {
          "table": "warehouses",
          "record": {
            "id": "WH_e37f7ded5bca",
            "name": "Warehouse-66abe",
            "manager_person_id": "P_09c87158598d"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_99d5a3a3e01e",
            "warehouse_id": "WH_e37f7ded5bca",
            "role": "warehouse_outbound_duty",
            "person_id": "P_09c87158598d",
            "valid_from": "2027-05-26T09:00:00+08:00",
            "valid_to": null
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

## NF11

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-5e2038",
      "region": "East China",
      "sku": "TM-0B7D3",
      "at": "2027-06-20T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-0B7D3 for customer Company-5e2038 in East China, and the email of the person on outbound duty at that warehouse at 2027-06-20T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_fe89c18ab116",
            "name": "Company-5e2038",
            "region": "East China",
            "default_warehouse_id": "WH_3a07e34e7cfc"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_f615a4ad1e76",
            "customer_id": "C_fe89c18ab116",
            "status": "completed",
            "placed_at": "2027-06-12T09:00:00+08:00",
            "completed_at": "2027-06-15T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "people",
          "record": {
            "id": "P_b9f6a96dc85f",
            "name": "Person-8e379",
            "work_email": "contact.4227d0e8c39d5ca6@example.com"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_2d131694e92b",
            "customer_id": "C_fe89c18ab116",
            "status": "completed",
            "placed_at": "2027-06-08T09:00:00+08:00",
            "completed_at": "2027-06-17T09:00:00+08:00"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_90ac5bdee286",
            "warehouse_id": "WH_fab385610a1d",
            "role": "warehouse_outbound_duty",
            "person_id": "P_b664180c11c4",
            "valid_from": "2027-06-16T09:00:00+08:00",
            "valid_to": null
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_b4f3fa62d562",
            "order_id": "O_f615a4ad1e76",
            "order_line_ids": [
              "L_b4f3fa62d562"
            ],
            "warehouse_id": "WH_cfe52dbb6110",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-06-13T09:00:00+08:00",
            "delivered_at": "2027-06-15T09:00:00+08:00"
          }
        },
        {
          "table": "shipments",
          "record": {
            "id": "S_2d131694e92b",
            "order_id": "O_2d131694e92b",
            "order_line_ids": [
              "L_2d131694e92b"
            ],
            "warehouse_id": "WH_fab385610a1d",
            "purpose": "fulfilment",
            "status": "delivered",
            "dispatched_at": "2027-06-13T09:00:00+08:00",
            "delivered_at": "2027-06-15T09:00:00+08:00"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_407f352e6e90",
            "warehouse_id": "WH_cfe52dbb6110",
            "role": "warehouse_outbound_duty",
            "person_id": "P_b9f6a96dc85f",
            "valid_from": "2027-06-16T09:00:00+08:00",
            "valid_to": null
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_b4f3fa62d562",
            "order_id": "O_f615a4ad1e76",
            "sku": "CP-39B40",
            "quantity": 1
          }
        },
        {
          "table": "order_lines",
          "record": {
            "id": "L_2d131694e92b",
            "order_id": "O_2d131694e92b",
            "sku": "TM-0B7D3",
            "quantity": 2
          }
        },
        {
          "table": "people",
          "record": {
            "id": "P_b664180c11c4",
            "name": "Person-cd31f",
            "work_email": "contact.8b167aa53fc8de3e@example.com"
          }
        }
      ]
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

## NF12

```json
{
  "task": {
    "kind": "full",
    "inputs": {
      "customer_name": "Company-885160",
      "region": "East China",
      "sku": "TM-C579E",
      "at": "2027-07-02T09:00:00+08:00"
    },
    "request": "Using the public business rules, find the actual shipping warehouse for SKU TM-C579E for customer Company-885160 in East China, and the email of the person on outbound duty at that warehouse at 2027-07-02T09:00:00+08:00. Submit order_id, warehouse_id, person_id and email.",
    "public_context": "Public business rules (order of operations unspecified): consider only orders with status=completed and select the latest by placed_at. The order line must match the task sku. Count only shipments with purpose=fulfilment and a status other than cancelled or superseded. The assignment must have role warehouse_outbound_duty and satisfy valid_from <= at < valid_to. A null valid_to means no upper bound.\nInitial records: validated target records are as reliable as actual tool observations and may be used immediately without querying them again. Other supplied records are genuine but may belong to a different chain. Having an ID alone does not mean the full record was acquired. Use only the tools listed for this task. The absence of an optional tool does not make the task unsolvable.\nProcess feedback: each newly acquired target record earns one point. A target returned among the candidates counts as acquired even if it has not been selected. Repeats, failures and unrelated records add no progress. Achievements supplied initially earn no new points. Full success requires a correct answer and all target achievements. Test-time feedback hides process points and answer correctness.",
    "initial_records": {
      "validated_target_records": [
        {
          "table": "customers",
          "record": {
            "id": "C_dd95c4c53636",
            "name": "Company-885160",
            "region": "East China",
            "default_warehouse_id": "WH_881a6272d2cd"
          }
        },
        {
          "table": "orders",
          "record": {
            "id": "O_01446a17fc4b",
            "customer_id": "C_dd95c4c53636",
            "status": "completed",
            "placed_at": "2027-06-24T09:00:00+08:00",
            "completed_at": "2027-06-27T09:00:00+08:00"
          }
        }
      ],
      "additional_records": [
        {
          "table": "people",
          "record": {
            "id": "P_d408ffc26dc9",
            "name": "Person-b35da",
            "work_email": "contact.9ee0c5c2ec57614a@example.com"
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_37b8a0865622",
            "warehouse_id": "WH_e7c95c32f9d4",
            "role": "warehouse_outbound_duty",
            "person_id": "P_84228303dc0c",
            "valid_from": "2027-06-28T09:00:00+08:00",
            "valid_to": null
          }
        },
        {
          "table": "assignments",
          "record": {
            "id": "ASG_a18e25cee7ae",
            "warehouse_id": "WH_881a6272d2cd",
            "role": "warehouse_outbound_duty",
            "person_id": "P_d408ffc26dc9",
            "valid_from": "2027-06-28T09:00:00+08:00",
            "valid_to": null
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
