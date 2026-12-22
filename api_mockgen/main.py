#!/usr/bin/env python3
import argparse
from .generator import generate_mock

def main():
    parser = argparse.ArgumentParser(description='Generate mock API endpoints from a spec file.')
    parser.add_argument('command', help='Subcommand, e.g., generate')
    parser.add_argument('spec', help='Path to spec file (YAML)')
    parser.add_argument('--out', default='./mocks', help='Output directory')
    args = parser.parse_args()
    if args.command == 'generate':
        generate_mock(args.spec, args.out)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
