# Spotube SM

A modified version of [Spotube](https://github.com/team-spotube/spotube) for Windows, started in December 2026.
Not made or supported by the Spotube team. Please report problems with this version here, not to them.

**Changes:** SM logo instead of the "Spotube" text, no "Support Spotube" entry in the side menu, own app icon,
updates come from this page. Everything else is Spotube as its team made it.

**Download:** the newest `Spotube-SM-windows-setup.exe` is under [Releases](../../releases/latest).

**How it works:** once a day `.github/workflows/build.yml` looks for a new Spotube version, applies
`apply_changes.py` and publishes an installer. The changed source code is attached to every release.

If you like Spotube, [support its team](https://spotube.org).

Licence: AGPL-3.0-or-later, like Spotube (see `LICENSE`).
