# Offline operator workflow

Run with an already installed supported Node version (ECC requires Node 18 or later):

```sh
node --test tests/ci/archicad-devkit-watch.test.js
node scripts/ci/archicad-devkit-watch.js < projected-releases.json
```

The input is an array of at most 100 release objects and at most 256 KiB. Use metadata only: `tag_name`, `draft`, `prerelease` from the official Graphisoft release listing. No assets, descriptions, project data, credentials or downloads are required. A fictional example:

```json
[{"tag_name":"30.3100","draft":false,"prerelease":false}]
```

Only compare numeric stable tags. "not_observed" means the supplied snapshot did not contain that major, not that it has been withdrawn. "older" can indicate a truncated snapshot; never automatically downgrade a baseline. Newer tags flag review, not installation or compatibility. Baseline is the highest of each observed major in the 16-release official snapshot read 2027-01-01. Review source pagination before any future baseline change.

The GitHub workflow stub has a false job condition and no schedule; it intentionally performs no hosted work. Activation, any fetch logic, or automatic baseline update is not authorized by this increment. Existing SDK licence and native application compatibility must be reviewed separately.

Parsing limits: extra fields are ignored, explicitly excluded draft/pre-release rows do not need valid tags, and ordinary JSON parsing uses the last value for duplicate object keys. Supply an official or manually validated projection; this is not an authenticity verifier for arbitrary input.
