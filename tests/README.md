# Streamflow Tests

This directory contains tests for the Streamflow workflow engine.

## Test Structure

- `conftest.py`: Common test configuration
- `mocks.py`: Mock implementations of protocols for testing
- `integration/`: Integration tests for the complete workflow
- `unit/`: Unit tests for individual components (to be added)

## Running Tests

Run all tests from the project root:

```bash
python -m pytest tests/
```

Run a specific test module:

```bash
python -m pytest tests/integration/test_workflow.py
```
