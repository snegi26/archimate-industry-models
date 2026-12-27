"""Operational technology security segment.

The controllers behind water, power and cold storage: kept apart, watched, and safe to run by hand.

Threats and risks follow The Open Group's risk and security overlay (white paper W172): a threat or
loss event is a business event, a risk is an assessment, a control objective is a goal and a control
measure is a requirement. The "Risk overlay" property names the role of each element.

Elements: key -> (ArchiMate type, name, documentation).
Relationships carry their exchange-format ID explicitly, so entries can be added,
moved between segments or deleted without renumbering anything.
"""
from archikit import R

LABEL = 'Operational technology security'
DESCRIPTION = 'The controllers behind water, power and cold storage: kept apart, watched, and safe to run by hand.'

ELEMENTS = {
    'ba_eng': ('BusinessActor', 'Field engineers', 'Run the utilities and can work every one of them by hand.'),
    'br_safety': ('BusinessRole', 'Site safety officer', 'Can stop any utility, and no system can overrule that.'),
    'bs_util': ('BusinessService', 'Water, power and cold storage', 'What a relief site needs before anything else.'),
    'bp_util': ('BusinessProcess', 'Run field utilities', 'Day-to-day running of the utilities at a relief site.'),
    'bp_operate': ('BusinessProcess', 'Operate & check safety', 'Watch the readings and test the water by hand.'),
    'bp_maint': ('BusinessProcess', 'Allow supervised maintenance', 'Open remote access for one job and watch it.'),
    'bp_manual': ('BusinessProcess', 'Switch to manual control', 'Cut the controllers off and carry on by hand.'),
    'g_safe': ('Goal', 'Keep people safe first', 'Safe water, safe power and usable medicines.'),
    'p_safe': ('Principle', 'Safety, then availability, then secrecy', 'OT puts these in a different order from office IT.'),
    'te_ot': ('BusinessEvent', 'Remote maintenance access is abused', 'A supplier’s connection is used by someone else.'),
    'te_bridge': ('BusinessEvent', 'Malware spreads from the site network', 'It crosses to machines that were never meant to be reachable.'),
    'rk_ot': ('Assessment', 'Unsafe water or spoiled medicines', 'A controller is told to do the wrong thing.'),
    'rk_bridge': ('Assessment', 'Utilities stop in mid-operation', 'Controllers or their screens stop working.'),
    'rq_vendor': ('Requirement', 'Supervised, time-limited remote access', 'Off by default, opened for one job, watched and recorded.'),
    'rq_zone': ('Requirement', 'Keep OT in its own zone with one conduit', 'Everything else between OT and the site network is blocked.'),
    'rq_manual': ('Requirement', 'Run safely by hand with every network off', 'Tested before each deployment.'),
    'rq_passive': ('Requirement', 'Watch OT traffic without touching it', 'Active scans can upset old controllers.'),
    'c_ot': ('Constraint', 'OT security standards (NIST SP 800-82, ISA/IEC 62443)', 'NIST SP 800-82 Rev. 3 is the final edition; Rev. 4 was a public draft in late 2026. ISA/IEC 62443 gives the zones and conduits used here.'),
    'z_ot': ('Grouping', 'OT zone', 'Controllers, panels and the machines they run.'),
    'z_dmz': ('Grouping', 'Conduit', 'The only way between the two zones.'),
    'z_site': ('Grouping', 'Site IT zone', 'The edge node and tablets.'),
    'eq_water': ('Equipment', 'Water purification unit', 'Makes drinking water for the site.'),
    'eq_power': ('Equipment', 'Field power unit', 'Generators and batteries.'),
    'eq_cold': ('Equipment', 'Medical cold store', 'Keeps vaccines and medicines at a safe temperature.'),
    'dv_plc': ('Device', 'Field controllers', 'Small industrial controllers, one for each machine.'),
    'dv_panel': ('Device', 'Operator panel', 'Local screen and buttons, next to the machines.'),
    'cn_ot': ('CommunicationNetwork', 'OT network', 'Links only the controllers, the panel and the gateway.'),
    'n_diode': ('Node', 'One-way gateway', 'Lets readings out and nothing in.'),
    'n_jump': ('Node', 'Maintenance access point', 'Unplugged unless a job is under way.'),
    'ac_util': ('ApplicationComponent', 'Utilities monitor', 'Collects readings at the site and flags unsafe values.'),
    'as_util': ('ApplicationService', 'Utility readings', 'Water made, fuel left and store temperature.'),
}

PROPERTIES = {
    'g_safe': {'Risk overlay (W172)': 'Control objective'},
    'p_safe': {'Rationale': 'A wrong setting can hurt people.', 'Implications': 'No security measure may block a safety stop.'},
    'te_ot': {'Risk overlay (W172)': 'Threat event', 'ATT&CK technique': 'T0886 Remote Services (ICS)'},
    'te_bridge': {'Risk overlay (W172)': 'Threat event', 'ATT&CK technique': 'Not mapped to one technique'},
    'rk_ot': {'Risk overlay (W172)': 'Risk', 'Likelihood': 'Low', 'Impact': 'High', 'Main weakness': 'Supplier access is often left open', 'Residual risk': 'Low'},
    'rk_bridge': {'Risk overlay (W172)': 'Risk', 'Likelihood': 'Medium', 'Impact': 'High', 'Main weakness': 'Old controllers cannot be patched quickly', 'Residual risk': 'Low'},
    'rq_vendor': {'Risk overlay (W172)': 'Control measure', 'CSF 2.0 function': 'Protect', 'Priority': 'Must', 'Source': 'NIST SP 800-82 Rev. 3'},
    'rq_zone': {'Risk overlay (W172)': 'Control measure', 'CSF 2.0 function': 'Protect', 'Priority': 'Must', 'Source': 'ISA/IEC 62443-3-2'},
    'rq_manual': {'Risk overlay (W172)': 'Control measure', 'CSF 2.0 function': 'Recover', 'Priority': 'Must', 'Source': 'Safety principle'},
    'rq_passive': {'Risk overlay (W172)': 'Control measure', 'CSF 2.0 function': 'Detect', 'Priority': 'Must', 'Source': 'NIST SP 800-82 Rev. 3'},
    'c_ot': {'Priority': 'Must', 'Source': 'NIST SP 800-82 Rev. 3; ISA/IEC 62443'},
    'ac_util': {'Building block': 'ABB'},
}

RELATIONSHIPS = [
    R('id-rel-901', 'te_ot', 'Association', 'rk_ot'),
    R('id-rel-902', 'te_bridge', 'Association', 'rk_bridge'),
    R('id-rel-903', 'rk_ot', 'Influence', 'g_safe', influence='-'),
    R('id-rel-904', 'rk_bridge', 'Influence', 'g_safe', influence='-'),
    R('id-rel-905', 'rq_vendor', 'Association', 'rk_ot'),
    R('id-rel-906', 'rq_zone', 'Association', 'rk_bridge'),
    R('id-rel-907', 'rq_manual', 'Association', 'rk_ot'),
    R('id-rel-909', 'rq_manual', 'Realization', 'p_safe'),
    R('id-rel-910', 'p_safe', 'Realization', 'g_safe'),
    R('id-rel-912', 'rq_vendor', 'Association', 'c_ot'),
    R('id-rel-913', 'rq_passive', 'Association', 'c_ot'),
    R('id-rel-914', 'n_jump', 'Realization', 'rq_vendor'),
    R('id-rel-915', 'n_diode', 'Realization', 'rq_zone'),
    R('id-rel-916', 'ba_eng', 'Assignment', 'bp_operate'),
    R('id-rel-917', 'ba_eng', 'Assignment', 'bp_maint'),
    R('id-rel-918', 'ba_eng', 'Assignment', 'bp_manual'),
    R('id-rel-919', 'br_safety', 'Assignment', 'bp_manual'),
    R('id-rel-920', 'bp_util', 'Composition', 'bp_operate'),
    R('id-rel-921', 'bp_util', 'Composition', 'bp_maint'),
    R('id-rel-922', 'bp_util', 'Composition', 'bp_manual'),
    R('id-rel-923', 'bp_manual', 'Realization', 'rq_manual'),
    R('id-rel-924', 'bp_util', 'Realization', 'bs_util'),
    R('id-rel-925', 'bp_util', 'Realization', 'cap_ot'),
    R('id-rel-926', 'bs_util', 'Serving', 'ba_unit'),
    R('id-rel-927', 'z_ot', 'Aggregation', 'dv_plc'),
    R('id-rel-928', 'z_ot', 'Aggregation', 'dv_panel'),
    R('id-rel-929', 'z_ot', 'Aggregation', 'eq_water'),
    R('id-rel-930', 'z_ot', 'Aggregation', 'eq_power'),
    R('id-rel-931', 'z_ot', 'Aggregation', 'eq_cold'),
    R('id-rel-932', 'z_ot', 'Aggregation', 'cn_ot'),
    R('id-rel-933', 'z_dmz', 'Aggregation', 'n_diode'),
    R('id-rel-934', 'z_dmz', 'Aggregation', 'n_jump'),
    R('id-rel-935', 'z_site', 'Aggregation', 'n_edge'),
    R('id-rel-936', 'z_site', 'Aggregation', 'ac_util'),
    R('id-rel-937', 'dv_plc', 'Serving', 'eq_water'),
    R('id-rel-938', 'dv_plc', 'Serving', 'eq_power'),
    R('id-rel-939', 'dv_plc', 'Serving', 'eq_cold'),
    R('id-rel-940', 'dv_panel', 'Serving', 'dv_plc'),
    R('id-rel-941', 'cn_ot', 'Association', 'dv_plc'),
    R('id-rel-942', 'cn_ot', 'Association', 'dv_panel'),
    R('id-rel-943', 'cn_ot', 'Association', 'n_diode'),
    R('id-rel-944', 'cn_ot', 'Association', 'n_jump'),
    R('id-rel-945', 'n_diode', 'Serving', 'ac_util'),
    R('id-rel-946', 'ac_util', 'Realization', 'as_util'),
    R('id-rel-947', 'as_util', 'Serving', 'bp_operate'),
    R('id-rel-948', 'ac_util', 'Flow', 'ac_picture', name='water, fuel and temperature'),
]
