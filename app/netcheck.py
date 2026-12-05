import subprocess


def parse_ports(text):
    """Turn "22, 80,443" into [22, 80, 443], ignoring blanks."""
    ports = []
    for part in text.split(","):
        part = part.strip()
        if part:
            port = int(part)
            if not 0 < port < 65536:
                raise ValueError(f"invalid port: {port}")
            ports.append(port)
    return ports


def ping(host):
    result = subprocess.run(f"ping -c 1 {host}", shell=True, capture_output=True)
    return result.returncode == 0
