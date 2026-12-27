# Validation results

Run on 27 December 2026 against the published version of each model.

| Model | Schema | Elements | Relationships checked | Views checked | Problems |
| --- | --- | --- | --- | --- | --- |
| [SkyArc Airways](../model/skyarc-airways-archimate.xml) | Valid | 595 | 1,385 | 28 | 0 |
| [Larkwater Bank](../industries/bank/dist/larkwater-bank-archimate.xml) | Valid | 384 | 677 | 31 | 0 |
| [Valmere Defence Force](../industries/defense/dist/valmere-defence-archimate.xml) | Valid | 271 | 521 | 15 | 0 |

The schema, relationship rules, diagram direction and coverage are now checked on every pull request, for all
models in this repository. Viewpoints are still checked by hand.

## What is checked

| Check | Source of the rules |
| --- | --- |
| XML schema | Open Group ArchiMate Model Exchange File Format 3.1, `archimate3_Diagram.xsd` |
| Relationship rules | ArchiMate 3.2 relationship table, as shipped with Archi (`relationships.xml`) |
| Diagram direction | Every connection on a view runs the same way as its relationship |
| Coverage | Every element appears on at least one view |
| Viewpoints | Each view declares a standard viewpoint only where Archi's viewpoint definition allows all its element types; mixed views use Layered |

The schema imports the W3C `xml.xsd` for `xml:lang`. To validate offline, place a local copy of
`xml.xsd` beside the ArchiMate schema files.

## Reproduce

    pip install -r requirements.txt
    python tools/validate.py model/skyarc-airways-archimate.xml --xsd path/to/xsd --rules path/to/relationships.xml
    python tools/validate.py industries/bank/dist/larkwater-bank-archimate.xml --xsd path/to/xsd --rules path/to/relationships.xml
    python tools/validate.py industries/defense/dist/valmere-defence-archimate.xml --xsd path/to/xsd --rules path/to/relationships.xml
