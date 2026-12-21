"""Customer experience domain.

Customer servicing, digital self-service, customer data and consent, notifications and care.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between domains or deleted without renumbering anything.
"""
from ._base import R

LABEL = 'Customer experience'
DESCRIPTION = 'Customer servicing, digital self-service, customer data and consent, notifications and care.'

ELEMENTS = {
    'rq_notify': ('Requirement', 'Notify affected passengers within 5 minutes', 'Push, SMS or email with a re-booking option once a disruption is confirmed.'),
    'ba_pax': ('BusinessActor', 'Passenger', 'A person travelling on a SkyArc flight.'),
    'ba_care': ('BusinessActor', 'Customer Care team', 'Contact-centre and airport agents.'),
    'br_cust': ('BusinessRole', 'Customer', 'Whoever buys and travels; served by every customer-facing service.'),
    'bp_care': ('BusinessProcess', 'Provide care', 'Meals, hotels and compensation as the rules require.'),
    'bo_pax': ('BusinessObject', 'Customer profile', 'Who the customer is, preferences and consents.'),
    'bo_bpass': ('BusinessObject', 'Boarding pass', 'Permission to board a flight.'),
    'rep_bpass': ('Representation', 'Mobile or printed boarding pass', 'Barcode form of the boarding pass.'),
    'ac_cdp': ('ApplicationComponent', 'Customer data platform', 'Unified customer profile.'),
    'ac_notify': ('ApplicationComponent', 'Notification hub', 'Push, SMS and email.'),
    'as_profile': ('ApplicationService', 'Customer profile service', 'Read and update the customer profile.'),
    'as_notify': ('ApplicationService', 'Passenger notification service', "Send a message on the passenger's preferred channel."),
    'do_profile': ('DataObject', 'Customer profile record', 'Golden customer record.'),
    'grp_cust': ('Grouping', 'Customer applications', 'Customer data, loyalty and messaging.'),
    'ac_consent': ('ApplicationComponent', 'Consent management', "Records passengers' marketing and processing consents."),
    'as_consent': ('ApplicationService', 'Consent service', 'Check and record consent for a purpose.'),
    'bp_enq': ('BusinessProcess', 'Handle customer enquiry', 'Answer questions and make changes through chat, with hand-off to an agent.'),
    'ac_oneid': ('ApplicationComponent', 'IATA ONE ID biometric identity service', 'Privacy-preserving digital travel credential and opt-in biometric touchpoints for seamless airport check-in and boarding.'),
    'bf_care': ('BusinessFunction', 'Customer care function', 'Answers customers and provides care during disruption.'),
}

PROPERTIES = {
    'do_profile': {'Classification': 'Personal', 'Data owner': 'Customer experience director', 'Retention': 'Account lifetime + 2 years'},
    'rq_notify': {'Priority': 'Must', 'Source': 'Customer experience goal; passenger rights rules'},
    'ac_cdp': {'Building block': 'ABB'},
    'ac_notify': {'Building block': 'ABB'},
    'ac_consent': {'Building block': 'ABB'},
    'ac_oneid': {'Building block': 'ABB'},
}

RELATIONSHIPS = [
    R('id-rel-024', 'rq_notify', 'Realization', 'o_rebook'),
    R('id-rel-080', 'ba_pax', 'Assignment', 'br_cust'),
    R('id-rel-084', 'ba_care', 'Assignment', 'br_agent'),
    R('id-rel-121', 'ba_care', 'Assignment', 'bp_care'),
    R('id-rel-132', 'rep_bpass', 'Realization', 'bo_bpass'),
    R('id-rel-142', 'ac_cdp', 'Realization', 'as_profile'),
    R('id-rel-145', 'ac_notify', 'Realization', 'as_notify'),
    R('id-rel-155', 'as_profile', 'Serving', 'bp_select'),
    R('id-rel-161', 'as_notify', 'Serving', 'bp_inform'),
    R('id-rel-168', 'ac_cdp', 'Serving', 'ac_offer'),
    R('id-rel-186', 'ac_cdp', 'Access', 'do_profile', access='ReadWrite'),
    R('id-rel-189', 'do_profile', 'Realization', 'bo_pax'),
    R('id-rel-195', 'ac_cdp', 'Realization', 'cap_data'),
    R('id-rel-203', 'ac_notify', 'Realization', 'rq_notify'),
    R('id-rel-204', 'ac_cdp', 'Realization', 'p_cust'),
    R('id-rel-211', 'grp_cust', 'Aggregation', 'ac_cdp'),
    R('id-rel-212', 'grp_cust', 'Aggregation', 'ac_loy'),
    R('id-rel-213', 'grp_cust', 'Aggregation', 'ac_notify'),
    R('id-rel-342', 'ac_consent', 'Realization', 'as_consent'),
    R('id-rel-346', 'as_consent', 'Serving', 'bp_retain'),
    R('id-rel-347', 'as_consent', 'Serving', 'ac_cdp'),
    R('id-rel-350', 'ac_cdp', 'Flow', 'ac_lake', name='profiles (pseudonymised)'),
    R('id-rel-356', 'grp_cust', 'Aggregation', 'ac_consent'),
    R('id-rel-470', 'ba_care', 'Assignment', 'bp_enq'),
    R('id-rel-471', 'bp_enq', 'Realization', 'cap_cs'),
    R('id-rel-581', 'ac_consent', 'Realization', 'rq_privacy'),
    R('id-rel-613', 'bp_care', 'Triggering', 'bp_settle'),
    R('id-rel-636', 'grp_cust', 'Aggregation', 'ac_oneid'),
    R('id-rel-650', 'ac_oneid', 'Serving', 'bp_ci'),
    R('id-rel-651', 'ac_oneid', 'Realization', 'cap_checkin'),
    R('id-rel-652', 'ac_oneid', 'Flow', 'ac_dcs', name='verified biometric token'),
    R('id-rel-942', 'ac_cdp', 'Flow', 'ac_cleanroom', name='hashed passenger IDs'),
    R('id-rel-1114', 'ba_care', 'Assignment', 'bf_care'),
    R('id-rel-1115', 'bf_care', 'Composition', 'bp_enq'),
    R('id-rel-1116', 'bf_care', 'Aggregation', 'bp_care'),
    R('id-rel-1117', 'bf_care', 'Realization', 'cap_cs'),
]
