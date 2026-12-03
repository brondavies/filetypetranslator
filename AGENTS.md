# File Type Translator (FTT)

Mime type / file category lookup by extension, shipped as three packages built from one generator.

## Areas

| Area | What | Test (from repo root) |
| --- | --- | --- |
| `src/netstandard/` | Generator (`FTT`), .NET library (`FTTLib`, nuget `FTTLib.dll`), tests. See [its AGENTS.md](src/netstandard/AGENTS.md) | `dotnet build src/netstandard/FTT/FTT.slnx -c Release` then `dotnet test src/netstandard/FTT/FTT.slnx -c Release --no-build` |
| `src/node/` | npm `fttlib`; `dist/FTT.js` (CommonJS) | `cd src/node && npm test` |
| `src/python/` | PyPI `fttlib`; `fttlib/FTT.py` | `cd src/python && python -m unittest discover -s test -t test -v` |

CI (`.github/workflows/ci.yml`) runs all three on Windows. VS Code tasks in `.vscode/tasks.json` wrap the same commands.

## Rules

- **Never hand-edit generated output:** `FTTLib/FTT.generated.cs`, `node/dist/FTT.js`, `python/fttlib/FTT.py`. Change the generator or its templates and regenerate (see [src/netstandard/AGENTS.md](src/netstandard/AGENTS.md)).
- **All three builds must behave the same.** A lookup change lands in C#, JS and Python together, with a test in each suite.
- **Versions move in lockstep** across `FTTLib.csproj`, `FTTLib.dll.nuspec`, `src/node/package.json` and `src/python/pyproject.toml`. CI fails if they differ.
- **Release notes** live in the `# Releases` section of each README: root (all packages, and the nuget readme), `src/node/README.md`, `src/python/README.md`. Add a line to each affected one when bumping.
- **Versioning:** a major version only for API contract changes (return types or shapes, the set of categories). Data refreshes and behaviour fixes within the contract are minor releases, even when results change.
- **Releasing** = push a `v<version>` tag. CI publishes to nuget, npm and PyPI via trusted publishing (`release` environment).
- Commit messages: one short imperative line.
