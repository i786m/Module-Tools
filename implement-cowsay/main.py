import argparse
import cowsay

def main():
    args = parse_args()
    print(cowsay.get_output_string(args.animal, ' '.join(args.message)))

def parse_args():
    parser = argparse.ArgumentParser(description='A simple implementation of cowsay in Python.')
    parser.add_argument('message', nargs='+', help='The message to be displayed.')
    parser.add_argument('--animal', type=str, default='cow', help='The animal to be used (default: cow).', choices=cowsay.char_names)
    return parser.parse_args()

if __name__ == '__main__':
    main()
