# Degen-1: first desk build (Rev A)

This is a **ground-only educational kit**, not a satellite or flight
hardware. No onboard power, battery, radio, metal fasteners, launch
or structural loading. No physical print, fit or camera run has been
performed by the project. The kit combines an existing webcam target
exercise with a separate passive 1U-sized teaching model. It does
not mount the camera in or on the frame.

1. Extract this ZIP into a new folder. Read [first desk build guide](review/Hobbyist_Start_Here.md)
   for the complete shared bill of materials, assembly order and recording
   checklist. Start with things you own; no printer or camera purchase needed
   for the synthetic demo.
2. Run the byte/structure check, in the extracted root:
   `python3 verify_kit.py` (Windows: `py -3 verify_kit.py`). This checks the
   kit contents against its manifest; it is not signer authentication.
3. Start [offline demo](software/offline/README.md#start-here-no-hardware-demo).
   Windows PowerShell: `py -3 -m venv .venv`,
   `.\.venv\Scripts\python.exe -m pip install Pillow`,
   `.\.venv\Scripts\python.exe software/offline/demo.py demo-output`.
   macOS/Linux: `python3 -m venv .venv`,
   `.venv/bin/python -m pip install Pillow`,
   `.venv/bin/python software/offline/demo.py demo-output`.
   Open demo-output/print.html. No camera needed; choose a fresh destination
   each run. Python/Pillow install may require internet, actual demo does not.
4. Build [tabletop target](review/Tabletop_Photo_Bench.md); its
   [optional template](review/Tabletop_Photo_Target_Letter.pdf) is included.
   Follow [local camera recipe](review/Cabled_Camera_Bench.md). Real camera
   and physical paper first-use checks remain untested.
5. If compatible PLA printer access exists, extract
   [rail ZIP](drawings/freecad/rail_mockup/step31-pla-reference.zip); one rail
   and two brackets first following [rail practice](review/Passive_Rail_Mockup.md).
   [Crossbar ZIP](drawings/freecad/frame_mockup/crossbar-pla-reference.zip)
   and [frame practice](review/Passive_Frame_Mockup.md) are next only after
   successful dry-placement. No screws, loads or standing/lifting the shell.
6. Optional digitally verify each STL archive using Python standard library:
   `python3 drawings/freecad/rail_mockup/verify_rail_mockup.py`
   and `python3 drawings/freecad/frame_mockup/verify_crossbars.py`.
   The exact standalone source STEP files and MIT notices are included.
   Full original assembled STEP and broader spacecraft evidence are NOT
   included. Some relative links in the copied engineering guides lead to
   those documents, which are available in the full branch:
   [Degen-1 engineering branch](https://github.com/degenerateearth/AI-Spacecraft/tree/degen-1/engineering-completion),
   [G1 gate](https://github.com/degenerateearth/AI-Spacecraft/blob/degen-1/engineering-completion/review/First_Engineering_Gate.md),
   [source archive](https://github.com/degenerateearth/AI-Spacecraft/tree/degen-1/engineering-completion/SOURCES/components/BIRDS4_Structure).
   Main is unchanged and does not yet point to this branch. The ZIP is
   not a standalone full-satellite repo or an independent engineering audit.

No new licenses are asserted. BIRDS-4 upstream CAD and procedure
MIT notices are retained; original project code and materials remain
under their existing repository terms. The original design is not
released for fabrication or flight. No physical print or The Print Test
has been established.
