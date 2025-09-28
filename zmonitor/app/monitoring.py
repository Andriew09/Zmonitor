import psutil

def get_cpu_usage():
    return {
        "total": psutil.cpu_percent(interval=1),
        "per_core": psutil.cpu_percent(interval=1, percpu=True)
    }

def get_memory_usage():
    mem = psutil.virtual_memory()
    return {
        "total": round(mem.total / (1024**3), 2),
        "used": round(mem.used / (1024**3), 2),
        "percent": mem.percent
    }

def get_disk_usage():
    disk = psutil.disk_usage("/")
    return {
        "total": round(disk.total / (1024**3), 2),
        "used": round(disk.used / (1024**3), 2),
        "percent": disk.percent
    }
