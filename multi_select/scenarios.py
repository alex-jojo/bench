"""English work orders and public fact definitions for the two execution protocols."""


FACT_DEFINITIONS = {
    "GB": """- birthday is true when "Birthday occasion" is marked Yes on the order slip and false when it is marked No.
- member is true when the customer is a store member and false when they have no store membership.
- first_order is true for the customer's first purchase from this store and false when they have bought here before.
- gift_wrap is true when "Gift wrapping" is marked Yes on the order slip and false when it is marked No.
- courier is true for courier delivery and false for pickup at the counter.""",
    "PR": """- settlement_region is domestic when payments are settled domestically and overseas when they are settled abroad.
- settlement_channel is direct for direct payment and platform for payment through a platform.
- data_access is none when the supplier has no data access, anonymous for access to anonymous data, or personal for access to personal data.
- onsite_service is true when the supplier's staff will work on site and false when they will provide all services off site.
- supplier_tier is the tier named in the application, either standard or premium.""",
    "MR": """- presentation is true when a presentation is planned and false when none is planned.
- remote_attendees is true when anyone will join remotely and false when everyone will attend in person.
- training is true for a training session and false for a regular meeting with no training session.
- large_meeting is true when the organizer describes the group as large and false when they describe it as small.
- breakout_groups is true when attendees will split into smaller groups and false when they will stay together as one group.""",
    "OL": """- cohort_training is true when the employee will attend cohort training and false when they will not attend.
- company_equipment is true when the company will issue equipment to the employee and false when it will issue none.
- cross_city_move is true when the employee is moving from another city and false when they are staying in the same city.
- support_requested is true when the employee has requested relocation support and false when they have made no such request.
- normally_remote is true when the employee usually works remotely and false when they usually work on site.""",
}


def fact_definitions(instance):
    return "### Fact definitions\n\n" + FACT_DEFINITIONS[instance[:2]]


def gift_order(order):
    customer = "The customer is a store member." if order["member"] else "The customer has no store membership."
    purchase = ("This is their first purchase from this store." if order["first_order"]
                else "They have bought from this store before.")
    delivery = ("They requested courier delivery." if order["courier"]
                else "They'll collect it at the counter.")
    occasion = "Yes" if order["birthday"] else "No"
    wrap = "Yes" if order["gift_wrap"] else "No"
    choices = (f'"{occasion}" for both "Birthday occasion" and "Gift wrapping"'
               if occasion == wrap else f'"{occasion}" for "Birthday occasion" and "{wrap}" for "Gift wrapping"')
    return f"{customer} {purchase} {delivery} On the order slip, they marked {choices}."


def supplier_profile(profile, supplier="The supplier"):
    region = {"domestic": "domestically", "overseas": "overseas"}[profile["settlement_region"]]
    channel = {"direct": "by direct payment", "platform": "through a payment platform"}[profile["settlement_channel"]]
    service = "will work on site" if profile["onsite_service"] else "will provide all services off site"
    access = {"none": "will have no data access", "anonymous": "will have access to anonymous data",
              "personal": "will have access to personal data"}[profile["data_access"]]
    return (f"{supplier} has applied under our {profile['supplier_tier']} supplier tier. "
            f"Payments will be settled {region} {channel}. The supplier's staff {service} and {access}.")


def organizer_note(booking):
    size = "a large group" if booking["large_meeting"] else "a small group"
    attendance = "Some people will join remotely." if booking["remote_attendees"] else "Everyone will attend in person."
    event = "a training session" if booking["training"] else "a regular meeting with no training session"
    presentation = "We'll have a presentation" if booking["presentation"] else "We haven't planned a presentation"
    groups = "split into breakout groups" if booking["breakout_groups"] else "stay together as one group"
    return (f'From the organizer\n\n"We\'re {size}. {attendance} This is {event}. '
            f'{presentation}, and we\'ll {groups}."')


def onboarding_details(flags):
    move = "They're moving from another city" if flags["cross_city_move"] else "They're staying in the same city"
    support = "have requested relocation support" if flags["support_requested"] else "haven't requested relocation support"
    remote = "usually work remotely" if flags["normally_remote"] else "usually work on site"
    equipment = "we'll issue company equipment" if flags["company_equipment"] else "we won't issue company equipment"
    training = "They'll attend cohort training." if flags["cohort_training"] else "They won't be attending cohort training."
    return f"{move} and {support}. They'll {remote} and {equipment}. {training}"


def table(headers, rows):
    lines = [headers, ["---"] * len(headers), *rows]
    return "\n".join("| " + " | ".join(line) + " |" for line in lines)


def catalog_table(catalog, label):
    return table(("ID", label), catalog.items())


def gift_task(initial):
    order = initial["order"]
    destination = "courier delivery" if order["courier"] else "pickup"
    box = ("The box currently contains " + ", ".join(initial["box"]) + "." if initial["box"]
           else "There's an empty box on the counter.")
    return "\n\n".join((
        f"# Gift counter · {'Courier delivery' if order['courier'] else 'Customer pickup'}",
        gift_order(order), f"{box} Pack it according to this store's policy and seal it for {destination}.",
        "Shelf labels\n\n" + catalog_table(initial["shelf"], "Item"),
        f"Use pack to add one unit by shelf ID. Once packed, an item stays in the box. "
        f"You have {initial['calls_left']} calls, including seal.",
    ))


def supplier_task(initial):
    from parallel_review_env.catalog import CHECKS

    app = initial["application"]
    application_id = app["application_id"]
    documents = []
    for check, handle in app["material_handles"].items():
        title, description = CHECKS[check].split(": ", 1)
        documents.append((check, f"{handle} · {title}", description[0].upper() + description[1:]))
    return "\n\n".join((
        f"# Procurement desk · Supplier application {application_id}",
        supplier_profile(app["profile"], "Supplier " + app["supplier_name"]),
        f"Please review {application_id} under our supplier policy. To examine a document on file, "
        f"use inspect with application ID {application_id} and the check ID.",
        table(("Check ID", "Document on file", "What the check covers"), documents),
        f"File one report for {application_id} using submit_report. Include each applicable check once, with "
        "the finding and evidence ID from its inspection. If you find a defect, finish the remaining "
        "applicable checks before filing. Use approve if all applicable materials pass and request_changes "
        f"if any fail. You have {initial['tool_call_budget']} calls, including filing the report.",
    ))


def room_task(case_id, initial):
    switches = ((key, device, "On" if key in initial["on"] else "Off") for key, device in initial["devices"].items())
    return "\n\n".join((
        f"# Room setup · Booking {case_id} at venue {initial['venue']}", organizer_note(initial["booking"]),
        "Please get the room ready under this venue's setup policy. When you arrive, the wall panel shows "
        "the following switch positions.", table(("Switch", "Device", "Current position"), switches),
        "Use set_device to change one switch at a time. When the room is set for this booking, confirm with "
        f"ready. You have {initial['calls_left']} calls, including confirmation.",
    ))


def letter_task(initial):
    order = initial["work_order"]
    reference = order["reference"]
    templates = []
    for key, template in initial["catalog"].items():
        values = " · ".join(f"{field} = {reference[field]}" for field in template["fields"])
        templates.append((key, template["title"], values))
    return "\n\n".join((
        f"# People Operations · Welcome letter request {order['id']}",
        f"Please prepare the welcome letter for our new {reference['position']}, who starts on "
        f"{reference['start_date']}. " + onboarding_details(order["flags"]),
        f"The draft is empty. Use company {initial['company']}'s policy to decide which sections belong in "
        "the letter. The mail-merge sheet has an entry for every available template. For each section you "
        "use, copy its field names and values exactly as shown.",
        table(("Section ID", "Template", "Mail-merge fields and values"), templates),
        "Use write_section to append each required section once. When the letter is complete, file it with "
        f"submit. You have {initial['calls_left']} calls, including submission.",
    ))


def selection_task(case):
    family = case["instance"][:2]
    title, describe, request, label = {
        "GB": ("Gift counter", gift_order, "Which shelf items belong in this order?", "Item"),
        "PR": ("Procurement desk", supplier_profile, "Which checks apply to this supplier?", "Check"),
        "MR": ("Room setup", organizer_note, "Which devices should be on when the room is ready?", "Device"),
        "OL": ("People Operations", onboarding_details, "Which sections belong in the welcome letter?", "Template"),
    }[family]
    return "\n\n".join((f"# {title} · {case['instance']}/{case['case']}", describe(case["profile"]),
                         request, catalog_table(case["catalog"], label)))
