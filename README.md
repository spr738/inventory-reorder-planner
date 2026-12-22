# Reorder points with demand variability

**Target role:** Supply Chain Analyst

A standalone portfolio exercise implementing reorder points with demand variability. The input in `demo.json` is synthetic. The implementation uses Python's standard library.

## Run

```bash
python project.py
python -m unittest -v
```

Provide your own JSON input using `python project.py path/to/input.json`. The demo file shows the expected shape. Output is printed as JSON.

## Method and scope

The calculation is implemented in `project.py`. Tests check known results from the example. Review input assumptions and validate against domain data before using the result in production.

## Evidence to add

Document the source and limitations of a real dataset, compare against a baseline and explain the decisions you made. No production deployment or measured business impact is claimed.

## Method and assumptions

The reorder point combines mean demand during lead time with a normal-approximation safety stock. Demand is assumed independent and lead time fixed. Validate the service factor against empirical demand.
