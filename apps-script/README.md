# Python Journey on Google Apps Script

This folder contains the Apps Script web entry point and manifest. The build
script copies the current LMS and its three embedded studio lessons into
Apps-Script-compatible HTML files:

```powershell
python scripts/build_apps_script.py
```

The `.clasp.json` points at the Script ID supplied for this task. Direct upload
is not available from this session: Google requires an authenticated Apps
Script API connection, and no connected Google integration is available here.
To continue from a machine signed in to the same Google account, install
`@google/clasp`, enable the Apps Script API in Script settings, and run
`clasp login`.

Before uploading, pull/clone the target into a separate folder and compare its
files with these generated sources. The target may contain code that must be
preserved. Only after reviewing that comparison, copy the generated files into
the target checkout and use `clasp push` without `--force`.

The web app manifest limits access to the deploying account (`MYSELF`). The
studio pages are embedded in iframes, so `Code.gs` enables `ALLOWALL` framing;
keep the web app access private while testing.

The page stores learner progress in browser storage, as the local LMS does.
The Code.gs endpoint does not read or write Drive files, Sheets, or user data.
Supplementary week materials link to the repository on GitHub.
