# Validation results

Run on 27 December 2026 against version 8 of the model.

```
Schema: valid
Relationship rules: 1385 checked
Diagrams: 28 views checked
595 elements, 1385 relationships, 0 problems
```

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
    cd src && python build_model.py --xsd path/to/xsd
