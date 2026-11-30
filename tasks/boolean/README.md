# Boolean rule classification

For each complete observation, submit one of the four labels allowed by the instance. Each instance has 20 public historical submissions and 12 held-out cases. The [family guide](../../bool/README.md) covers the common Boolean definitions and native CLIs.

| Environment | Instances | Training evidence | Held-out cases | Execution and scoring |
| --- | --- | --- | --- | --- |
| [Email priority](email-priority/README.md) | MX01–MX12 | [MX01](../../storage/balanced_mail_order_en_v1/mail/instances/MX01/training20/trajectories.jsonl) | [MX01](../../storage/balanced_mail_order_en_v1/mail/instances/MX01/test12/public/questions.jsonl) | [Protocol](../../skill_experiments/bool_protocol.py) · [Grader](../../skill_experiments/adapters.py) |
| [Checkout promotions](checkout-promotions/README.md) | OD01–OD12 | [OD01](../../storage/balanced_mail_order_en_v1/order/instances/OD01/training20/trajectories.jsonl) | [OD01](../../storage/balanced_mail_order_en_v1/order/instances/OD01/public/test12.jsonl) | [Protocol](../../skill_experiments/bool_protocol.py) · [Grader](../../order_checkout_env/environment.py) |
| [Code review routing](code-review-routing/README.md) | CO01–CO12 | [CO01](../../code_review_routing_pilot/data12_balanced/CO01/public/training20.jsonl) | [CO01](../../code_review_routing_pilot/data12_balanced/CO01/public/test12.jsonl) | [Protocol](../../skill_experiments/bool_protocol.py) · [Grader](../../code_review_routing_pilot/episode.py) |
| [Hotel booking](hotel-booking/README.md) | HT01–HT12 | [By company](../../hotel_booking_env/historical_references.json) | [HT01](../../hotel_booking_env/public/en/HT01/test12.jsonl) | [Protocol](../../skill_experiments/bool_protocol.py) · [Grader](../../hotel_booking_env/__init__.py) |

The numbered links open the first instance. Substitute another listed instance ID in that path. Shared sources identify instances within the file or in the linked loader.
