""" This file is the part of 'gradio/cli.py' for printing the environment info
for the cli command 'gradio environment'
"""
import platform
from importlib import metadata as importlib_metadata

from packaging.requirements import InvalidRequirement, Requirement


def print_environment_info():
    print("Gradio Environment Information:")

    print("Operating System: ", platform.system())
    print("\n")

    for package_name in ["gradio", "gradio_client"]:
        try:
            package_version = importlib_metadata.version(package_name)
            print(f"{package_name} version: ", package_version)

            print(f"\n{package_name} Dependencies:")
            for req_str in importlib_metadata.requires(package_name) or []:
                try:
                    req = Requirement(req_str)
                except InvalidRequirement:
                    continue
                # Skip optional extras / non-applicable markers
                if req.marker is not None and not req.marker.evaluate({"extra": ""}):
                    continue
                try:
                    print(f"  {req.name}: {importlib_metadata.version(req.name)}")
                except importlib_metadata.PackageNotFoundError:
                    print(f"  {req.name}: not installed")

            print("\n")
        except importlib_metadata.PackageNotFoundError:
            print(f"{package_name} package is not installed.")
