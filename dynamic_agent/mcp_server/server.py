import sys
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

from flask import Flask, request, jsonify
from mcp_server.registry import ComponentRegistry


app = Flask(__name__)
registry = ComponentRegistry()

def mount_routes():
    components = registry.load_components()

    for comp_name, routes in components.items():
        for route, handler in routes.items():

            full_path = f"/{comp_name}{route}"

            app.add_url_rule(full_path, full_path, handler, methods=["POST"])

            print(f"Mounted route: {full_path}")

mount_routes()

if __name__ == "__main__":
    app.run(port=8000)
