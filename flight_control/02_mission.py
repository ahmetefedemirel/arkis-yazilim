import time
from pymavlink import mavutil


def set_mode(master, mode_name):
    mode_id = master.mode_mapping().get(mode_name)
    if mode_id is None:
        raise ValueError(f"Mod bulunamadı: {mode_name}")
    master.mav.set_mode_send(
        master.target_system,
        mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
        mode_id
    )


def arm_vehicle(master):
    master.mav.command_long_send(
        master.target_system, master.target_component,
        mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
        0, 1, 0, 0, 0, 0, 0, 0
    )
    print("ARM bekleniyor...")
    master.motors_armed_wait()
    print("Araç ARM edildi.")


def takeoff(master, target_alt_m=20):
    master.mav.command_long_send(
        master.target_system, master.target_component,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
        0, 0, 0, 0, 0, 0, 0, target_alt_m
    )
    print(f"{target_alt_m} m irtifaya kalkış komutu gönderildi.")


def goto_waypoint(master, lat, lon, alt_m):
    master.mav.set_position_target_global_int_send(
        0, master.target_system, master.target_component,
        mavutil.mavlink.MAV_FRAME_GLOBAL_RELATIVE_ALT_INT,
        0b0000111111111000,
        int(lat * 1e7), int(lon * 1e7), alt_m,
        0, 0, 0, 0, 0, 0, 0, 0
    )
    print(f"Waypoint gönderildi: ({lat}, {lon}, {alt_m} m)")


if __name__ == "__main__":
    master = mavutil.mavlink_connection('udp:127.0.0.1:14550') # UDP port SITL'ın çalıştığı porta göre güncellenmelidir.
    master.wait_heartbeat()
    print("Bağlantı kuruldu.")
    set_mode(master, 'GUIDED')
    print("GUIDED mod komutu gönderildi.")
    arm_vehicle(master)
    takeoff(master, 20)
    time.sleep(10)  # Gerçek uygulamada GLOBAL_POSITION_INT ile irtifa kontrol et
    # Örnek waypoint (SITL başlangıç koordinatına yakın bir nokta seç)
    goto_waypoint(master, -35.3620, 149.1652, 20)
    time.sleep(15)
    set_mode(master, 'RTL')
    print("RTL moduna geçildi, kalkış noktasına dönülüyor.")
