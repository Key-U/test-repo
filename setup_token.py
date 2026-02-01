#!/usr/bin/env python3
"""Anthropic API token setup utility.

Helps configure and validate an Anthropic API key for local development.
Stores the token in a .env file for use by applications.
"""

import argparse
import os
import re
import sys

ENV_FILE = ".env"
TOKEN_ENV_VAR = "ANTHROPIC_API_KEY"
TOKEN_PREFIX = "sk-ant-"


def validate_token_format(token: str) -> bool:
    """Check if the token matches the expected Anthropic API key format."""
    return bool(re.match(r"^sk-ant-api03-[A-Za-z0-9_-]{90,}$", token))


def read_env_file() -> dict[str, str]:
    """Read existing .env file and return key-value pairs."""
    env_vars = {}
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, _, value = line.partition("=")
                    env_vars[key.strip()] = value.strip().strip("\"'")
    return env_vars


def write_env_file(env_vars: dict[str, str]) -> None:
    """Write key-value pairs to the .env file."""
    with open(ENV_FILE, "w") as f:
        for key, value in env_vars.items():
            f.write(f'{key}="{value}"\n')


def setup_token(token: str, force: bool = False) -> None:
    """Store the Anthropic API token in the .env file."""
    env_vars = read_env_file()

    if TOKEN_ENV_VAR in env_vars and not force:
        print(f"An Anthropic API key is already configured in {ENV_FILE}.")
        print("Use --force to overwrite it.")
        sys.exit(1)

    if not validate_token_format(token):
        print(f"Warning: Token does not match expected Anthropic format ({TOKEN_PREFIX}api03-...).")
        response = input("Continue anyway? [y/N]: ").strip().lower()
        if response != "y":
            print("Aborted.")
            sys.exit(1)

    env_vars[TOKEN_ENV_VAR] = token
    write_env_file(env_vars)
    print(f"Anthropic API key saved to {ENV_FILE}")


def show_status() -> None:
    """Show whether a token is currently configured."""
    # Check .env file
    env_vars = read_env_file()
    if TOKEN_ENV_VAR in env_vars:
        token = env_vars[TOKEN_ENV_VAR]
        masked = token[:10] + "..." + token[-4:] if len(token) > 14 else "****"
        print(f"Token in {ENV_FILE}: {masked}")
    else:
        print(f"No token found in {ENV_FILE}")

    # Check environment variable
    env_token = os.environ.get(TOKEN_ENV_VAR)
    if env_token:
        masked = env_token[:10] + "..." + env_token[-4:] if len(env_token) > 14 else "****"
        print(f"Token in environment: {masked}")
    else:
        print("No token found in environment")


def remove_token() -> None:
    """Remove the Anthropic API token from the .env file."""
    env_vars = read_env_file()
    if TOKEN_ENV_VAR in env_vars:
        del env_vars[TOKEN_ENV_VAR]
        write_env_file(env_vars)
        print(f"Anthropic API key removed from {ENV_FILE}")
    else:
        print(f"No Anthropic API key found in {ENV_FILE}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Set up and manage your Anthropic API token."
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # setup command
    setup_parser = subparsers.add_parser("set", help="Set the Anthropic API token")
    setup_parser.add_argument("token", help="Your Anthropic API key")
    setup_parser.add_argument(
        "--force", "-f", action="store_true", help="Overwrite existing token"
    )

    # status command
    subparsers.add_parser("status", help="Show current token status")

    # remove command
    subparsers.add_parser("remove", help="Remove the stored token")

    args = parser.parse_args()

    if args.command == "set":
        setup_token(args.token, force=args.force)
    elif args.command == "status":
        show_status()
    elif args.command == "remove":
        remove_token()
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
