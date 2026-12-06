# Databricks Job Invoker

A small Python helper that triggers Databricks jobs with parameters, the way you would call an API, and optionally waits for the run to finish.

## How it works

`JobInvoker` wraps the [Databricks SDK](https://github.com/databricks/databricks-sdk-py) `WorkspaceClient`:

- `invoke(job_id, parameters, wait=True, timeout=3600)` submits a run with notebook parameters
- When `wait=True`, it polls the run until it completes and returns the run ID and final status

## Usage

```bash
pip install databricks-sdk
```

Authenticate the SDK the usual way, for example with `DATABRICKS_HOST` and `DATABRICKS_TOKEN` environment variables or a `~/.databrickscfg` profile. Then:

```python
from job_invoker import JobInvoker

invoker = JobInvoker()
result = invoker.invoke(job_id=123, parameters={"run_date": "2026-01-01"})
print(result)
```

See the examples at the bottom of `job_invoker.py`.

## Tech stack

Python · Databricks SDK · Databricks Jobs

## License

[MIT](LICENSE)
