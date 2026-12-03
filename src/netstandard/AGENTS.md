# src/netstandard

| Project | Notes |
| --- | --- |
| `FTT/` | Generator console app (net10.0, Windows only). Solution: `FTT/FTT.slnx` |
| `FTTLib/` | The library. Targets `netcoreapp3.1;netstandard2.0;net48`; net48 needs Windows |
| `FTTLibTests/` | MSTest |

## Regenerating

`FTT` downloads freedesktop shared-mime-info and jshttp/mime-db (`FTT/Sources.cs`) and rewrites all three libraries.

- Run from `FTT/bin/Debug` as cwd (VS Code task **dotnet: run generator**). Output paths are relative to cwd, which is why `FTT.csproj` sets `AppendTargetFrameworkToOutputPath=false`.
- Output ordering is ordinal, so a run with unchanged sources must produce no diff. Review the diff of every regenerated file before committing.
- Code templates: `FTT/Properties/JavascriptClass.js` and `PythonClass.py`, embedded via `Resources.resx`.
- When freedesktop's glob weights pick the wrong type for an extension, pin it in `extensionOverrides` (`FTT/Sources.cs`) rather than editing output.
- Compare old vs new `getMimeType` results for every extension before committing a refresh; upstream remaps existing extensions.

## File categories

Categories are hand-maintained in three places that must stay in sync:

- `FTTLib/FTT.categories.cs`
- `FTT/Properties/JavascriptClass.js` (`getFileCategory`)
- `FTT/Properties/PythonClass.py` (`getFileCategory`)

Add an extension as a quoted literal. The generator rewrites literals that match a known extension into constants, in place. Unlisted extensions fall back to Image/Audio/Video by mime type family; listing one pins its category even if upstream changes its mime type.

## Pitfalls

- `FTT/gen/*` is xsd designer output; leave it alone (hence the `NoWarn` in `FTT.csproj`).
- `FTTLib.csproj` sets `EnableDefaultCompileItems=false`: new source files must be listed explicitly. Assembly metadata lives in the csproj.
- Adding or removing a target framework also means updating the `<files>` and `<dependencies>` in `FTTLib.dll.nuspec`. CI packs from that nuspec, not from the csproj.
- The root `README.md` is packed as the nuget readme.
