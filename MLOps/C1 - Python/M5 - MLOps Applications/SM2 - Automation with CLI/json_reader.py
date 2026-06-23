import sys
import json
import argparse

def formatter(string, sort_keys=True, indent=4):
    loaded_json = json.loads(string)
    return json.dumps(loaded_json, sort_keys=sort_keys, indent=indent)

def main(path):
    with open(path, 'r') as _f:
        print(
            formatter(_f.read())
        )

if __name__ == '__main__':
    #main(sys.argv[-1])
    parser = argparse.ArgumentParser(description="JSON file formatter")         # displayed when added -h
    parser.add_argument("--sort", action="store_true", help="set the sorting")
    args = parser.parse_args()
    print(args.sort)