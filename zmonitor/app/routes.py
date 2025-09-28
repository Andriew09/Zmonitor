from flask import Blueprint, render_template, jsonify
from .monitoring import get_cpu_usage, get_memory_usage, get_disk_usage
from .processes import list_processes, check_services
from .network import check_ports
from config import load_config-
from flask import request, redirect, url_for, flash


main = Blueprint("main", __name__)

@main.route("/")
def dashboard():
    return render_template("dashboard.html")

@main.route("/api/cpu")
def api_cpu():
    return jsonify(get_cpu_usage())

@main.route("/api/memory")
def api_memory():
    return jsonify(get_memory_usage())

@main.route("/api/disk")
def api_disk():
    return jsonify(get_disk_usage())


# Processus
@main.route("/api/processes")
def api_processes():
    return jsonify(list_processes())

# Services critiques
@main.route("/api/services")
def api_services():
    config = load_config()
    critical_services = config.get("services_critics", [])
    return jsonify(check_services(critical_services))

# Ports réseau
@main.route("/api/ports")
def api_ports():
    config = load_config()
    ports = config.get("ports", [])
    return jsonify(check_ports("127.0.0.1", ports))

# Page de réglages (interface)
@main.route("/settings", methods=["GET"])
def settings():
    config = load_config()
    return render_template("settings.html", config=config)

# API pour obtenir la config (JSON)
@main.route("/api/config", methods=["GET"])
def api_get_config():
    return jsonify(load_config())

# API pour mettre à jour la config (POST JSON)
@main.route("/api/config", methods=["POST"])
def api_update_config():
   
    """
    Attend un JSON avec la structure attendue, par ex:
    {
      "services_critics": ["ssh","nginx"],
      "ports": [22,80],
      "thresholds": {"cpu":90,"memory_free":10}
    }
    """
    try:
        data = request.get_json(force=True)
        # validation simple (on peut renfzmonitor/__pycache__orcer)
        if not isinstance(data, dict):
            return jsonify({"error": "payload must be a JSON object"}), 400

        # normalize keys minimalement
        services = data.get("services_critics", [])
        ports = data.get("ports", [])
        thresholds = data.get("thresholds", {})

        # validation légère
        if not isinstance(services, list) or not all(isinstance(s, str) for s in services):
            return jsonify({"error": "services_critics must be list of strings"}), 400
        if not isinstance(ports, list) or not all(isinstance(p, int) for p in ports):
            return jsonify({"error": "ports must be list of integers"}), 400
        if not isinstance(thresholds, dict):
            return jsonify({"error": "thresholds must be an object"}), 400

        new_conf = {
            "services_critics": services,
            "ports": ports,
            "thresholds": thresholds
        }

        save_config(new_conf)  # note le prefixe config.
        return jsonify({"status": "ok", "config": new_conf})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

