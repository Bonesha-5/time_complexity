import matplotlib.pyplot as plt
from flask import Flask, request, jsonify
import time
import base64
import io
import numpy as np
import matplotlib
matplotlib.use('Agg')  # draw in memory without displaying on screen

app = Flask(__name__)


def time_complexity_visualizer(algorithm, n_min, n_max, n_step):
    times = []
    input_sizes = list(range(n_min, n_max + n_step, n_step))

    fig, ax = plt.subplots()
    ax.set_xlabel("Input size")
    ax.set_ylabel("Running time (seconds)")
    ax.set_title("Algorithm Time Complexity")

    start_total = time.time()

    for n in input_sizes:
        start = time.time()
        algorithm(n)
        times.append(time.time() - start)

    total_time = time.time() - start_total

    ax.plot(input_sizes, times, marker="o")
    return fig, total_time


def linear_search(n):
    for i in range(n):
        if i == n-1:
            return i


def bubble_sort(n):
    arr = np.random.randint(0, 100, n)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr


def binary_search(n):
    arr = sorted(np.random.randint(0, 100, n))
    target = arr[-1]
    left, right = 0, n - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def nested_loops(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count


# Map algorithm names to functions
ALGORITHMS = {
    'bubble': bubble_sort,
    'linear': linear_search,
    'binary': binary_search,
    'nested': nested_loops,
    'exponential': nested_loops  # Using nested_loops for exponential as well
}


@app.route('/analyze', methods=['GET'])
def analyze():
    try:
        # Get query parameters
        algo_name = request.args.get('algo', '').lower()
        n = request.args.get('n', type=int)
        steps = request.args.get('steps', type=int)

        # Validate parameters
        if not algo_name:
            return jsonify({'error': 'Missing required parameter: algo'}), 400

        if n is None:
            return jsonify({'error': 'Missing required parameter: n'}), 400

        if steps is None:
            return jsonify({'error': 'Missing required parameter: steps'}), 400

        if algo_name not in ALGORITHMS:
            return jsonify({
                'error': f'Invalid algorithm. Choose from: {", ".join(ALGORITHMS.keys())}'
            }), 400

        if n <= 0 or steps <= 0:
            return jsonify({'error': 'n and steps must be positive integers'}), 400

        # Get the algorithm function
        algorithm = ALGORITHMS[algo_name]

        # Run the analysis
        fig, total_time = time_complexity_visualizer(algorithm, 10, n, steps)

        # Convert the plot to a base64 string
        buf = io.BytesIO()
        fig.savefig(buf, format='png', dpi=100, bbox_inches='tight')
        buf.seek(0)
        image_base64 = base64.b64encode(buf.read()).decode('utf-8')
        buf.close()
        plt.close(fig)  # Clean up the figure

        # Prepare the response
        response = {
            'algorithm': algo_name,
            'n': n,
            'steps': steps,
            'total_time': round(total_time, 4),
            'graph': image_base64
        }

        return jsonify(response), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'message': 'Time Complexity Analyzer API',
        'usage': 'GET /analyze?algo=<algorithm>&n=<max_size>&steps=<step_size>',
        'algorithms': list(ALGORITHMS.keys()),
        'example': '/analyze?algo=bubble&n=1000&steps=10'
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)
