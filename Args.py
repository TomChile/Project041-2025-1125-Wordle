import argparse
print("I am doing something")
# Create the parser
parser = argparse.ArgumentParser(description="A simple argparse example")

# Add arguments
parser.add_argument("debug", type=str, help="Enables debug", required=False, default=False)

# Parse the arguments
args = parser.parse_args()

# Access the arguments
print(f"Hello, {args.debug}!")
if args.debug:
    print("Debug enabled!")
