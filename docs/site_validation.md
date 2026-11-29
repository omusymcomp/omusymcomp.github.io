# Generated site validation

After a Hugo build, run `python scripts/validate_site.py`. The checker uses only the Python standard library.

GitHub Actions runs this check before uploading the Pages artifact. It verifies local HTML links, anchors, linked images and other assets, CSS URL/import targets, and language-switch destinations. A failure blocks deployment. The previous successful public site remains in place.

External URLs are not requested, to avoid flaky third-party network failures. This is a static check, not a browser layout, JavaScript, accessibility, or HTTP availability test. Inspect the Actions log for the source file and missing target.
