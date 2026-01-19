from analyzer import analyze_log_file
import tempfile

def test_log_analysis():
    sample_log = """\
127.0.0.1 - - "GET /home HTTP/1.1" 200 123
127.0.0.1 - - "GET /login HTTP/1.1" 404 234
INVALID LINE
127.0.0.1 - - "GET /error HTTP/1.1" 500 0
"""

    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as f:
        f.write(sample_log)
        f.flush()

        result = analyze_log_file(f.name)

    assert result["total_requests"] == 3
    assert result["server_errors"] == 1
    assert result["invalid_lines"] == 1
    assert result["status_counts"][200] == 1
    assert result["status_counts"][404] == 1
    assert result["status_counts"][500] == 1
