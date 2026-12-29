# NWB Benchmarks Results

Database for consolidating anonymous results from runs of the [NWB Benchmarks](https://nwb-benchmarks.readthedocs.io/en/latest/).

## Validation

Records that a pull request or a push to `dev` adds or changes are checked with the `validate` command of [nwb-benchmarks](https://github.com/NeurodataWithoutBorders/nwb-benchmarks). Existing records are not checked again. To run the same check locally, in an environment with nwb-benchmarks and its `database` and `figures` dependency groups:

```
nwb_benchmarks validate results/<new file>.json
```
