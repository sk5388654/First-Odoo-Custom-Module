# /opt/odoo19/odoo-custom-addons/first_odoo_custom_module/Hooks/hooks.py
import os
import subprocess

def build_react_app(cr, registry):
    """
    Post-init hook to build React app automatically
    """
    module_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    react_app_path = os.path.join(module_path, "react_app")  # your Vite React app folder

    # Install dependencies if node_modules is missing
    if not os.path.exists(os.path.join(react_app_path, "node_modules")):
        subprocess.run(["npm", "install"], cwd=react_app_path, check=True)
    
    # Run production build
    subprocess.run(["npm", "run", "build"], cwd=react_app_path, check=True)
    print("✅ React app built successfully during module installation.")