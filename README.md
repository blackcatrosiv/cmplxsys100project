# cmplxsys100project

Basic crowd evacuation simulation built with [Mesa](https://mesa.readthedocs.io/).

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python evacuation_model.py
```

The model places 100 people in a 20×20 m room and steps until everyone exits through a doorway on the right wall (or until 2000 steps). Progress prints each step; a matplotlib plot shows anyone still inside at the end.
