# ROMTool

ROMTool is a cross platform ROM maintenance utility for retro game collections.

## Vision

Maintain one clean master ROM library that can be deployed to multiple handhelds.

Supported devices:

- Steam Deck
- Anbernic RG Rotate
- Anbernic RG503
- Anbernic RG35XX SP
- AYN Thor

## Design Principles

- Safety first
- Read-only by default
- Never delete without confirmation
- Every change is logged
- Cross platform (macOS, Linux, Windows)

## Version 0.1

Audit only.

Features:

- Scan ROM library
- Count ROMs
- Detect AppleDouble files (._*)
- Detect .DS_Store
- Detect duplicate "(1)" files
- Detect numbered ROMs
- Detect wrong extensions
- Detect empty folders

No files are modified.


# ROMTool Roadmap

## Phase 1: Audit

✅ Project created
✅ CLI boots
⬜ Scan folders
⬜ Count ROMs
⬜ Detect AppleDouble files
⬜ Detect .DS_Store
⬜ Detect duplicate (1) files
⬜ Detect numbered ROMs
⬜ Detect wrong extensions
⬜ Detect empty folders

## Phase 2: Repair

⬜ Remove AppleDouble files
⬜ Rename numbered ROMs
⬜ Move wrong console files
⬜ Remove duplicates

## Phase 3: Optical Media

⬜ CHD conversion
⬜ M3U generation
⬜ Verify CUE/GDI

## Phase 4: Deployment

⬜ Steam Deck
⬜ RG Rotate
⬜ RG503
⬜ RG35XX SP
⬜ AYN Thor