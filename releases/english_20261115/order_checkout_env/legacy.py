"""Translate the original OD vocabulary when replaying explicitly supplied v1 data."""

TERMS = {
    "本店将为这笔订单结算哪一项优惠？请选择一项。":
        "Which promotion will this store apply at checkout? Choose one option.",
    "双倍积分": "Double points",
    "立减20元": "CNY 20 off",
    "免运费": "Free shipping",
    "无优惠": "No promotion",
    "历史已完成订单数": "prior_completed_orders",
    "会员状态": "membership_status",
    "普通用户": "Regular customer",
    "会员": "Member",
    "渠道": "order_channel",
    "网页": "Website",
    "商品小计（元，优惠前且不含运费）": "merchandise_subtotal_cny_before_discounts_excluding_shipping",
    "商品品牌": "product_brands",
    "含本店自有品牌": "Includes a store-brand item",
    "均为第三方品牌": "Third-party brands only",
    "下单日": "order_day",
    "星期一": "Monday",
    "星期二": "Tuesday",
    "星期三": "Wednesday",
    "星期四": "Thursday",
    "星期五": "Friday",
    "星期六": "Saturday",
    "星期日": "Sunday",
    "首单": "First order",
    "App下单": "Ordered through the app",
    "商品小计满200元": "Merchandise subtotal of at least CNY 200",
    "含自有品牌": "Includes a store-brand item",
    "周末下单": "Ordered on the weekend",
}


def as_english(value):
    if isinstance(value, dict):
        return {TERMS.get(k, k): as_english(v) for k, v in value.items()}
    if isinstance(value, list):
        return [as_english(v) for v in value]
    if isinstance(value, str):
        return TERMS.get(value, value)
    return value
