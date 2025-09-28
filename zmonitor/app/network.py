import socket

def check_ports(host="127.0.0.1", ports=[]):
    """
    Vérifie si les ports TCP spécifiés sont ouverts ou fermés.
    Retourne {port: True/False}
    """
    results = {}
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)  # timeout court
        try:
            s.connect((host, port))
            results[port] = True
        except (socket.timeout, ConnectionRefusedError, OSError):
            results[port] = False
        finally:
            s.close()
    return results
