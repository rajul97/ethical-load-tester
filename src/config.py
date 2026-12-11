TARGET_URL = "http://localhost:8000/"  # Only test servers you own or are authorised to test
NUM_REQUESTS = 100
CONCURRENT_REQUESTS = 10
DELAY_BETWEEN_REQUESTS = 0.1  # Prevents server overload
LOG_FILE = "logs/load_test.log"
CSV_FILE = "reports/load_test_results.csv"
GRAPH_FILE = "reports/load_test_graph.png"