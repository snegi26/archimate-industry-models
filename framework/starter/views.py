"""Diagram layouts. Coordinates are absolute; connections are added from the model."""
from archikit import make_view, row

VIEWS = [
    make_view(
        "thread", "One thread", "From driver to technology", viewpoint="Layered viewpoint", std="Layered",
        adm="Phases A to D", phases=["P/A", "B", "C", "D"], segment="core", stakeholders="Architects",
        concerns="Whether the thread is complete", blurb="Why the change is needed and what delivers it.", height=560,
        nodes=row(["drv_change", "g_faster", "rq_digital"], 20, w=220, gap=80)
        + row(["cap_service", "bp_serve"], 160, w=220, gap=80)
        + row(["wp_1", "ac_app", "as_serve"], 320, w=220, gap=80)
        + row(["n_cloud"], 460, w=220),
    ),
]
