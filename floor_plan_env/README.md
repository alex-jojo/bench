# Floor plan

FP01–FP12 are twelve drawing offices with different processing dependencies. Each office supplies twelve work orders, for 144 evaluation episodes per condition. A work order specifies the requested deliverable and the artifacts already on hand. Each tool call processes one step, inspects the current inventory, or submits the result. The evaluator checks whether the requested deliverable is ready and how many calls the agent used.

For example, FP01-T02 supplies a connected wall network and requests a door-position table. In that office the agent can resolve the scheduled door positions and then publish. Other offices require room boundaries before door positions can be resolved.

Run these commands from the repository root with Python 3.10 or later.

```sh
python -m floor_plan_env show --instance FP01 --case T02 --condition direct
python -m floor_plan_env show --instance FP01 --case T02 --condition given_rules
python -m floor_plan_env play --instance FP01 --case T02 --condition direct
python -m unittest floor_plan_env.test_protocol
```

`show` prints the opening messages. `given_rules` includes the selected office's processing and acceptance rules. `play` accepts one JSON action per line and prints a public receipt after each action, followed by a separate evaluator grade when the order ends. The [two-call example](design/FP01-T02.messages.json) contains the complete public conversation.

See the [office conventions and protocol](design/instance-variants.md), [public work orders](data/evaluation), and [private evaluator keys](data/private). The tests replay every example solution and independently count the shortest accepted action sequences for every order.
