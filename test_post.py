import requests
import json
import argparse

def parse_input():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        '--address',
        required=True,
        help='URL address of the API server'
    )

    args = parser.parse_args()
    return args

if __name__ == "__main__":
    input_v = parse_input()

    myobj = {
        'name': 'Gusuma',
        'program': 'stat'
    }

    x = requests.post(input_v.address, data=json.dumps(myobj))
    print(x.status_code)
    print(x.headers.get("Content-Type"))
    print(x.text[:500])
    
    output = json.loads(x.text)
    print(output['y'])