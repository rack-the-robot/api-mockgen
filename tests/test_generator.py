import tempfile
import os
import yaml
import json
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from api_mockgen.generator import generate_mock

def test_generate_mock():
    spec_content = {
        'endpoints': [
            {
                'name': 'get_user',
                'request': {'method': 'GET', 'path': '/user/{id}'},
                'response': {'status': 200, 'body': {'id': 123, 'name': 'John Doe'}}
            },
            {
                'name': 'create_user',
                'request': {'method': 'POST', 'path': '/user'},
                'response': {'status': 201, 'body': {'id': 456, 'name': 'Jane'}}
            }
        ]
    }
    with tempfile.TemporaryDirectory() as tmpdir:
        spec_path = os.path.join(tmpdir, 'spec.yaml')
        out_dir = os.path.join(tmpdir, 'mocks')
        with open(spec_path, 'w') as f:
            yaml.dump(spec_content, f)
        generate_mock(spec_path, out_dir)
        assert os.path.exists(os.path.join(out_dir, 'get_user.json'))
        assert os.path.exists(os.path.join(out_dir, 'create_user.json'))
        with open(os.path.join(out_dir, 'get_user.json')) as f:
            data = json.load(f)
        assert data['request']['method'] == 'GET'
        assert data['response']['status'] == 200
        print('All tests passed')

if __name__ == '__main__':
    test_generate_mock()
