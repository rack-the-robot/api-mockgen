import yaml, os, json

def generate_mock(spec_path, out_dir):
    with open(spec_path, 'r') as f:
        spec = yaml.safe_load(f)
    os.makedirs(out_dir, exist_ok=True)
    for endpoint in spec.get('endpoints', []):
        name = endpoint.get('name', 'unnamed')
        mock_data = {
            'request': endpoint.get('request', {}),
            'response': endpoint.get('response', {})
        }
        with open(os.path.join(out_dir, f'{name}.json'), 'w') as out_f:
            json.dump(mock_data, out_f, indent=2)
    print(f'Generated {len(spec.get('endpoints', []))} mock files in {out_dir}')
