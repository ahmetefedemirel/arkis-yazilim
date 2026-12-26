# Ortam Kurulum ve SITL Notları (1. Hafta)

## Sürümler
- **Sanallaştırma / OS:** OrbStack + Ubuntu 22.04.5 LTS
- **Python:** python3.10.12
- **ArduPilot SITL:** master (commit 5a89ce5d6d), ArduPlane -f quadplane (araç tipi ekipçe netleşecek)
- **QGroundControl:** 5.2

## SITL Başlatma Komutu
```bash
# macos (orbstack -> QGroundControl + yerel MAVLink):
sim_vehicle.py -v ArduPlane -f quadplane --out=host.orb.internal:14550 --out=127.0.0.1:14551

# windows WSL2 SITL başlatma komutu (kendi araç tipinizi, IP portunuzu güncelleyiniz)
sim_vehicle.py -v ArduPlane -f quadplane --out=udp:<WINDOWS_IP>:14550 --out=udp:127.0.0.1:14551
'''