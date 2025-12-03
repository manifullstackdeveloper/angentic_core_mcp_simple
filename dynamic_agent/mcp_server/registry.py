import importlib
import pkgutil
import mcp_server.components as components_pkg

class ComponentRegistry:
    def __init__(self):
        self.components = {}

    def load_components(self):
        

        # Discover modules in /components
        for loader, module_name, _ in pkgutil.iter_modules(components_pkg.__path__):
            module = importlib.import_module(f"mcp_server.components.{module_name}")

            if hasattr(module, "register"):
                component_name, routes = module.register()
                self.components[component_name] = routes

        print("Loaded Components:", list(self.components.keys()))
        return self.components
