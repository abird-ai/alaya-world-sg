# Reusable regional assets

Store independently editable regional components here: building families,
vegetation, materials, street furniture and architectural elements.

For a real contribution, use a small directory per asset containing its
original .blend or generator source, relative texture inputs, license and
provenance metadata. Keep render exports, LOD output and build caches out of
Git. A generator should be pinned and reproducible; AI generation creates
source artifacts, not a required AI call during each build.

Prefer one reusable building family plus text parameters over thousands of
nearly identical Blender files. Promote cross-region components into the
central library only when reuse justifies it.

[Pleated canopy](rainfold/pleat.json) is the editable Detail 4 drawing
for the four piers at [Rainfold Hall](../districts/rainfold-hall/README.md).
Original Ālaya art, MIT. The district owns the mounting points and walls.

[Monsoon](monsoon/family.json) is the first text-defined family (original
design, Ālaya contributors, MIT). Edit its floor pitch, bay sequence or
palette and rebuild [Toa Payoh Apex](../districts/toa-payoh-apex/court.json).
All four blocks use this source. Keep node references, site layout and
mapped evidence in the district, not in the family. See the
[limits of the interpretation](../districts/GEOGRAPHY.md#toa-payoh-apex).
