# Boolean rule classification

In the `bool` family, the model reads one complete observation and submits one of four labels. Each instance defines six Boolean facts, three ordered conditions and a default label. The first true condition determines the label. If all three conditions are false, the instance uses its default.

| Environment | Input | Output | Balanced dataset |
| --- | --- | --- | --- |
| [MX · Email priority](../email_classification_env/README.md) | One email | Priority P0–P3 | [MX01–MX12](../storage/balanced_mail_order_en_v1/mail/instances/) |
| [OD · Checkout promotions](../order_checkout_env/README.md) | One order | Checkout promotion | [OD01–OD12](../storage/balanced_mail_order_en_v1/order/instances/) |
| [CO · Code review routing](../code_review_routing_pilot/README.md) | One changed file path | Owning team | [CO01–CO12](../code_review_routing_pilot/data12_balanced/) |
| [HT · Hotel booking](../hotel_booking_env/README.md) | One business trip | Contract hotel | [HT01–HT12](../hotel_booking_env/public/en/) |

For example, [store OD01](../storage/balanced_mail_order_en_v1/order/instances/OD01/author/policy.json) awards double points if the customer is a member and the order includes a store-brand item. If that rule matches, the decision is complete even when a later rule also matches.

Each environment has 12 instances, each with 20 historical submissions and 12 held-out cases. A successful historical submission confirms the submitted label. A failed submission rules out that label for the observation. The four environments contain 576 held-out instance–case pairs in total.

## Native prompts and scoring

MX uses `submit_priority` and OD uses `submit` with the promotion in `action.arguments.label`. CO returns a single `team` field and HT returns a single `hotel` field. Run the native entry points from the repository root. For CO, `--balanced` selects the 36-path dataset used in this family.

```sh
python -B -m email_classification_env --instance MX01 --case Q01 show
python -B -m order_checkout_env messages --instance OD01 --case Q01 --condition given_rules
python -B code_review_routing_pilot/episode.py prompt CO01 Q01 --balanced --condition given_rules
python -B -m hotel_booking_env messages HT01 Q01 --condition given_rules
```
