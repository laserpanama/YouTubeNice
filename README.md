# Tube Sorter API Tester

This project contains a set of automated tests for the Tube Sorter API. The tests are written in Python using the `pytest` framework.

## Description

The test suite covers the primary endpoints of the Tube Sorter API to ensure they are functioning correctly. The tested endpoints include:

- **Health Check**: Verifies that the API is online and responsive.
- **Deduplicate URLs**: Ensures that the URL deduplication logic is working as expected.
- **Parse Playlist**: Checks that the API can correctly parse YouTube playlist URLs and handle invalid inputs.

## Setup

To run the tests, you need to set up a Python environment and install the required dependencies.

1.  **Prerequisites**:
    -   Python 3.7+

2.  **Installation**:
    Clone this repository and install the dependencies listed in `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Tests

You can run the entire test suite using `pytest`. For more detailed output, use the `-v` (verbose) flag:

```bash
pytest -v
```

### Configuration

The tests are configured to run against the production API by default: `https://tube-sorter.preview.emergentagent.com`.

You can target a different environment (e.g., a local or staging server) by setting the `TUBE_SORTER_API_URL` environment variable:

```bash
export TUBE_SORTER_API_URL="http://localhost:8000"
pytest -v
```
