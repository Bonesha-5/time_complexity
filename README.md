# Algorithm Time Complexity Analyzer API

A Flask-based REST API that analyzes and visualizes the time complexity of various algorithms.

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python app.py
```

The server will start on `http://localhost:3000`

## API Endpoints

### GET /analyze

Analyzes the time complexity of a specified algorithm.

**Query Parameters:**
- `algo` (required): Algorithm to analyze
  - Options: `bubble`, `linear`, `binary`, `nested`, `exponential`
- `n` (required): Maximum input size (number of elements)
- `steps` (required): Step size for input increments

**Example Request:**
```
http://localhost:3000/analyze?algo=bubble&n=1000&steps=10
```

**Response:**
```json
{
  "algorithm": "bubble",
  "n": 1000,
  "steps": 10,
  "total_time": 12.3456,
  "graph": "iVBORw0KGgoAAAANSUhEUgAA..."
}
```

**Response Fields:**
- `algorithm`: Name of the algorithm analyzed
- `n`: Maximum input size used
- `steps`: Step size used for increments
- `total_time`: Total time (in seconds) to run the entire analysis
- `graph`: Base64-encoded PNG image of the time complexity graph

### GET /

Returns API information and available algorithms.

## Algorithm Options

- **bubble**: Bubble Sort (O(n²))
- **linear**: Linear Search (O(n))
- **binary**: Binary Search (O(log n))
- **nested**: Nested Loops (O(n²))
- **exponential**: Exponential time (same as nested)

## Example Usage with curl

```bash
curl "http://localhost:3000/analyze?algo=bubble&n=1000&steps=10"
```

## Displaying the Graph

The `graph` field contains a base64-encoded PNG image. To display it:

**In browser:**
write
```
data:image/png;base64,string_provided_of_graph
```


## Notes

- Larger values of `n` will take longer to analyze, especially for O(n²) algorithms
- The analysis starts from input size 10 and goes up to `n` with the specified step size
- The graph shows running time vs input size