# inngest_test_v1

Trying out Inngest as an alternative to Temporal, using the same order flow
as temporal_test_v1 so the two are easy to compare. The order steps are plain
functions in `steps.py`; the Inngest wiring in `functions.py` just wraps them
as durable steps. A declined charge returns a failed result instead of
throwing, same as the Temporal version.

## Run it

```bash
pip install -e .
npx inngest-cli@latest dev    # local dev server
python -m orderflow.serve      # serves the functions on :8288
```

Trigger an order by sending the `shop/order.placed` event from the dev
server UI.

## Tests

```bash
pip install -e ".[test]"
pytest
```

The tests cover the step logic directly, no dev server needed.
