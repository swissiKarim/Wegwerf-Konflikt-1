import os

def test_k2e_file_exists_and_contains_k2e():
    path = os.path.join(os.path.dirname(__file__), '..', 'K2E.txt')
    with open(path) as f:
        content = f.read().strip()
    assert content == 'k2e'
