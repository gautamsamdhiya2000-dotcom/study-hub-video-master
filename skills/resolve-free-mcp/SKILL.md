---
name: resolve-free-mcp
description: Runbook for controlling DaVinci Resolve Free 21.2.x via MCP (`RLB_METADATA_TRANSPORT=true`): re-activating `resolve_mcp_bridge`, applying ASC CDL finishing grades (`SetCDL`), setting chapter markers, and working around Free scripting sandbox limits.
---

# DaVinci Resolve Free 21.2+ MCP Runbook

Use this workflow whenever the user opens a `.drp` project or wants grading, markers, or timeline management inside DaVinci Resolve Free `21.2.x`.

## 1. Sandbox Reality on Resolve Free 21.2+

- Free `21.2+` removes `loadfile`, `io`, and `Fusion:SavePrefs` from Lua runtime. External scripting (`fuscript` / `RLB` Fusion-prefs) will return empty.
- Therefore use **Metadata Transport** (`RLB_METADATA_TRANSPORT=true` in `mcp_config.json`) paired with `resolve_mcp_bridge.lua` inside Resolve's `Fusion/Scripts/Utility/`.

## 2. Keeping Bridge Alive

- **After every Resolve launch, project switch, or Deliver page render**, `resolve_mcp_bridge` stops responding (`resolve_gone` / `no_reply`).
- Simply tell the user to click **`Workspace > Scripts > resolve_mcp_bridge`** in Resolve once before continuing MCP calls.
- Respect the **8 KB max reply cap** in metadata mode when listing huge timelines/clips.

## 3. Color Grading (`SetCDL` instead of `SetLUT`)

- `Graph:SetLUT()` often fails silently via Free scripting bridges.
- Apply broadcast-safe warm-cinema finishing via **ASC CDL** (`TimelineItem:SetCDL`) directly on node 1 (e.g., `Slope="1.040 1.023 0.988"`, `Offset="0.000 0.002 0.009"`, `Power="1.075 1.075 1.066"`, `Saturation=1.07`), verify sample RGB deltas with Python, and always `SaveProject` after applying markers/CDL.

## 4. Re-Easing vs Re-Grading

- Timeline curves/text reveals inside an already-rendered `.mp4` cannot be re-eased inside Resolve. Re-render from the HTML/JS source (`tl-core.js` + `bezier_whip.js`) into a **new** `_BEZIER_FINAL.mp4`, then re-link/replace or re-apply CDL inside Resolve.
