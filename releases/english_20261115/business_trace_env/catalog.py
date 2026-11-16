"""Public tool schemas: basic record semantics, no complete target plan."""

LEGACY_CONTRACT = "br01_tools_v1"
DEPENDENCY_CONTRACT = "br01_line_fulfilment_v1"

CATALOG = {
    "search_customers": ("Find customers by exact name and region.", {"name": "str", "region": "str"}, {}),
    "get_customer": ("Read a customer record, including its default warehouse reference.", {"customer_id": "str"}, {}),
    "list_orders": ("List customer orders. You can filter by status and sort by time. A completed status means the original fulfilment was completed.", {"customer_id": "str"}, {"status": "str?", "order_by": "str", "descending": "bool", "limit": "int?"}),
    "get_order": ("Read the customer reference, status, placement time and completion time of an order.", {"order_id": "str"}, {}),
    "list_order_lines": ("List order lines, optionally filtered by SKU. Their return order does not indicate priority.", {"order_id": "str"}, {"sku": "str?"}),
    "get_order_line": ("Read an order line's order reference, SKU and quantity.", {"line_id": "str"}, {}),
    "list_shipments": ("List shipments for an order, optionally filtered by order line or purpose. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.", {"order_id": "str"}, {"order_line_id": "str?", "purpose": "str?", "valid_only": "bool"}),
    "get_shipment": ("Read a shipment's order, order lines, actual warehouse, purpose and status.", {"shipment_id": "str"}, {}),
    "get_warehouse": ("Read a warehouse record and its static manager_person_id.", {"warehouse_id": "str"}, {}),
    "list_assignments": ("List staff assignments for a warehouse, optionally filtered by role and at, sorted by valid_from. The validity interval is [start, end). A null end is unbounded.", {"warehouse_id": "str"}, {"role": "str?", "at": "str?", "descending": "bool", "limit": "int?"}),
    "get_assignment": ("Read a staff assignment. warehouse_outbound_duty means outbound duty and warehouse_returns_receiving means returns receiving.", {"assignment_id": "str"}, {}),
    "get_person": ("Read the person's name and work_email.", {"person_id": "str"}, {}),
    "submit_answer": ("Submit answer and end this attempt. The answer must include order_id, warehouse_id, person_id and email.", {"answer": "dict"}, {}),
}


def catalog_for(contract=LEGACY_CONTRACT):
    if contract == LEGACY_CONTRACT:
        return CATALOG
    if contract != DEPENDENCY_CONTRACT:
        raise ValueError("unknown tool contract: " + str(contract))
    catalog = {name: spec for name, spec in CATALOG.items() if name != "list_shipments"}
    catalog["list_line_shipments"] = (
        "List shipments for the specified order line. Use a line_id from an observed order line. purpose and valid_only refer to the shipment fields. fulfilment means original fulfilment and remedy means an after-sales replacement. valid_only excludes cancelled and superseded shipments.",
        {"line_id": "str"}, {"purpose": "str?", "valid_only": "bool"})
    return catalog


def validate(name, arguments, contract=LEGACY_CONTRACT):
    catalog = catalog_for(contract)
    if name not in catalog:
        raise ValueError("unknown tool")
    if not isinstance(arguments, dict):
        raise ValueError("arguments must be an object")
    _, required, optional = catalog[name]
    if set(required) - arguments.keys():
        raise ValueError("missing arguments: " + ", ".join(sorted(set(required) - arguments.keys())))
    if arguments.keys() - (required.keys() | optional.keys()):
        raise ValueError("unexpected argument")
    for key, value in arguments.items():
        kind = (required | optional)[key]
        if value is None and kind.endswith("?"):
            continue
        kind = kind.rstrip("?")
        valid = ((kind == "str" and isinstance(value, str) and bool(value.strip()))
                 or (kind == "bool" and isinstance(value, bool))
                 or (kind == "int" and type(value) is int and value > 0)
                 or (kind == "dict" and isinstance(value, dict)))
        if not valid:
            raise ValueError("invalid type or value for " + key)


def tool_schema(contract=LEGACY_CONTRACT):
    kinds = {"str": "string", "int": "integer", "bool": "boolean", "dict": "object"}
    output = []
    for name, (description, required, optional) in catalog_for(contract).items():
        properties = {}
        for key, kind in (required | optional).items():
            spec = {"type": [kinds[kind[:-1]], "null"] if kind.endswith("?") else kinds[kind]}
            if kind.rstrip("?") == "int":
                spec["minimum"] = 1
            properties[key] = spec
        output.append({"type": "function", "function": {"name": name, "description": description,
                       "parameters": {"type": "object", "properties": properties,
                                      "required": list(required), "additionalProperties": False}}})
    return output
