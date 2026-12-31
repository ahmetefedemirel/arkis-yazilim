from pymavlink import mavutil

# ArduPilot SITL varsayılan bağlantısı (gerekirse portu kendi kurulumuna göre değiştir)
master = mavutil.mavlink_connection('udp:127.0.0.1:14550')

print("Aracın heartbeat sinyali bekleniyor...")
master.wait_heartbeat()
print(f"Bağlandı! Sistem ID: {master.target_system}, Bileşen ID: {master.target_component}")

while True:
    msg = master.recv_match(type='GLOBAL_POSITION_INT', blocking=True, timeout=5)
    if msg:
        alt_m = msg.relative_alt / 1000.0
        lat = msg.lat / 1e7
        lon = msg.lon / 1e7
        print(f"Konum: ({lat:.6f}, {lon:.6f}) | İrtifa: {alt_m:.2f} m")
