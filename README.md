# Package Sorting

Sort packages into STANDARD, SPECIAL, or REJECTED based on volume, dimensions, and mass.

## Run
```bash
python -c "from main import sort; print(sort(100,100,100,1))"
```

## Tests
```bash
pip install -r requirements.txt
pytest -q
```
