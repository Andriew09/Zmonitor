import psutil
import time

def list_processes(limit=10):
    """
    Retourne une liste des processus actifs (les plus gourmands en CPU).
    Chaque processus contient : PID, nom, utilisateur, CPU%, RAM%, temps d'exécution
    """
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'username', 'cpu_percent', 'memory_percent', 'create_time']):
        try:
            info = proc.info
            uptime = time.time() - info['create_time']
            processes.append({
                "pid": info['pid'],
                "name": info['name'],
                "user": info['username'],
                "cpu": round(info['cpu_percent'], 2),
                "memory": round(info['memory_percent'], 2),
                "uptime": round(uptime, 2)  # secondes
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # Trier par CPU décroissant
    processes = sorted(processes, key=lambda p: p['cpu'], reverse=True)
    return processes[:limit]


def check_services(services_list):
    """
    Vérifie si les services critiques (par nom) sont actifs.
    Retourne un dict {service: status}
    """
    running = [p.info['name'] for p in psutil.process_iter(['name'])]
    result = {}
    for service in services_list:
        result[service] = service in running
    return result
