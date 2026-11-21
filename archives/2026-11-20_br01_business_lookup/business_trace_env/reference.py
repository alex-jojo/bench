"""Program reference plan. It reads public task inputs and tool observations only."""
from .core import timestamp
from .catalog import DEPENDENCY_CONTRACT


def execute(session, broad=False, noise=False):
    if "initial_records" in session.task:
        from .dependency_identification import execute_with_context
        return execute_with_context(session, {"warehouse_source": "fulfilment", "person_source": "duty"})
    inputs = session.task["inputs"]

    def call(tool, **arguments):
        event = session.step(tool, arguments)
        result = event["observation"]
        if not result.get("ok"):
            raise ValueError(result)
        return result

    customer = call("search_customers", name=inputs["customer_name"], region=inputs["region"])["records"][0]
    if broad:
        orders = call("list_orders", customer_id=customer["id"])["records"]
        order = max((r for r in orders if r["status"] == "completed"), key=lambda r: timestamp(r["placed_at"]))
        order = call("get_order", order_id=order["id"])["record"]
        lines = call("list_order_lines", order_id=order["id"])["records"]
        line = next(r for r in lines if r["sku"] == inputs["sku"])
        line = call("get_order_line", line_id=line["id"])["record"]
    else:
        order = call("list_orders", customer_id=customer["id"], status="completed", order_by="placed_at", descending=True, limit=1)["records"][0]
        line = call("list_order_lines", order_id=order["id"], sku=inputs["sku"])["records"][0]
    if session.tool_contract == DEPENDENCY_CONTRACT:
        shipments = call("list_line_shipments", line_id=line["id"], purpose="fulfilment", valid_only=True)["records"]
    else:
        shipments = call("list_shipments", order_id=order["id"], order_line_id=line["id"], purpose="fulfilment", valid_only=True)["records"]
    shipment = shipments[0]
    assignment = call("list_assignments", warehouse_id=shipment["warehouse_id"], role="warehouse_outbound_duty", at=inputs["at"])["records"][0]
    if noise:
        warehouse = call("get_warehouse", warehouse_id=shipment["warehouse_id"])["record"]
        call("get_person", person_id=warehouse["manager_person_id"])
    person = call("get_person", person_id=assignment["person_id"])["record"]
    call("submit_answer", answer={"order_id": order["id"], "warehouse_id": shipment["warehouse_id"],
                                 "person_id": person["id"], "email": person["work_email"]})
    return session
