# Framework: one toolchain, many industries

Shared tooling for the ArchiMate models in this repository. An industry model supplies content; the
framework checks it, writes the Open Exchange file and builds the showcase page.

## Start a new industry

1. Copy `framework/starter` to `industries/<name>`. The folder name must be a valid Python name.
2. Edit `config.py`: identifier, name, documentation, file name, segments, property names and page text.
3. State the assumptions behind each work package in `business_case.py` ([method](BUSINESS-CASE.md)).
4. Write one module per segment in `segments/`, starting with one thread from driver to technology.
5. Lay out the diagrams in `views.py`.
6. Build, validate and render:

       pip install -r requirements.txt
       python framework/build.py industries/<name> --xsd path/to/xsd
       python tools/validate.py industries/<name>/dist/<file>.xml --xsd path/to/xsd --rules path/to/relationships.xml
       node framework/render_views.js industries/<name>/dist      # PNGs; needs Playwright
       python tools/build_site.py                                # copies the page to docs/ for GitHub Pages

   `python tools/rebuild.py` rebuilds every model and page at once. Pull requests rebuild and validate all models,
   and a new `industries/<name>` folder is picked up without extra setup.

7. To include it in the comparison page, add it to `MODELS` in `compare/content.py` and fill in its cells.

## What an industry provides

| File | Must define |
| --- | --- |
| `config.py` | `IDENTIFIER`, `NAME`, `DOCUMENTATION`, `FILENAME`, `SEGMENTS`, `PINNED_PROPS`, `PAGE` |
| `business_case.py` | `CASE`, with one `WorkPackage` per work package in the model |
| `maturity.py` (optional) | `SCORECARD`, the architecture maturity levels ([method](MATURITY.md)) |
| `segments/<key>.py` | `LABEL`, `DESCRIPTION`, `ELEMENTS`, `PROPERTIES`, `RELATIONSHIPS` (same format as `src/domains`) |
| `views.py` | `VIEWS`, a list built with `make_view(...)`. `props={...}` adds extra view properties, such as a NAF viewpoint |

Conventions the page relies on:

- `PAGE["related"]` is optional: a list of (label, URL) links to the other models' published pages.
- Decisions are elements with keys `adr_001`, `adr_002`… named "ADR-001 Title", with the properties
  `Status`, `Domain`, `Owner`, `Review` and `Selected option`. Link each one by association to what it decides about.
- Work-package figures and recommendations come from `business_case.py`, through `PROPERTIES.update(CASE.properties())`.
  Never type them into a segment. The build also writes `dist/business-case.md`, which lists every assumption.
- `PAGE["case"]` is `CASE.page_data()`, which gives the page its totals.
- Capabilities with an `Investment focus` of Transform, Improve or Sustain are coloured as a heat map.
- The gap matrix comes from what each plateau aggregates, the triggering between plateaus, and the
  association from each gap to the plateau that closes it.

## What is checked

`build.py` stops on unknown keys, duplicate IDs, elements on no view or with no relationship, overlapping
or overflowing boxes, and labels too long for their box. `tools/validate.py` is the authority on the schema and the ArchiMate rules.
`render_views.js` lists the lines that cross a box, so you can move it.

Both rule files come from the [Archi repository](https://github.com/archimatetool/archi):
`org.opengroup.archimate.xmlexchange/xsd` and `com.archimatetool.model/model/relationships.xml`. The schemas
import `xml.xsd` from w3.org; to validate offline, point that `schemaLocation` at the local copy beside them.

## The airline model

`src/build_model.py` uses the same exporter with the airline's own content. Its commands and output are unchanged.
