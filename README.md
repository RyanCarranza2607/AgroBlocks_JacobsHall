# AgroBlocks at Jacobs Hall

AgroBlocks is our open-source set of printable growing cells. This repo has the STL files for three cell styles, their connectors, and a short guide for putting one together and running a growing trial.

**Start here:** [Read the illustrated builder's guide](docs/manual.pdf). The [figure files](docs/images/) are included separately. The [earlier editable HTML edition](docs/manual_previous.html) is kept for layout reference; its text does not match the current PDF.

| Cells | Attachments |
| --- | --- |
| [Microgreens](cells/microgreens/) | [Connectors](attachments/connectors/) |
| [Leafy greens](cells/leafy-greens/) | [Standard lids and bases](attachments/standard-lids/) |
| [Trellis](cells/trellis/) | [Hook attachment](attachments/hook-attachment/) |
| | [Growth pods](attachments/growth-pods/) |

## A first build

1. Pick a cell and download the STLs in its `print/` folder. The folder README lists the pieces.
2. Import parts in millimetres at 100% scale. Check the slicer preview for clean openings and drains.
3. Choose connector A or B with the small coupon, then use the same letter for the full connector, base, or trellis guide cap at that joint. The hook attachment includes its own fast cap.
4. Assemble one cell and pour water through it before adding growing medium. Use the manual's short trial log once it is planted.

The repo includes STL print files, the hook attachment source, and the editable manual. Editable CAD for the other parts, printer profiles, the display stand, and dowels are not included. The guide's CAD pictures are for identifying parts; use the files under `print/` for slicing.

## Reuse and contribute

The printable hardware designs and CadQuery source use [CERN-OHL-W-2.0](LICENSE.md); the guide and visuals use [CC BY 4.0](LICENSE.md). The full license texts are in [`LICENSES/`](LICENSES/). If you modify a part, include the changed design source and a short note on what you changed. New attachments are welcome.
