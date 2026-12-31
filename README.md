# ARKIS Yazılım

ArduPilot SITL, Python/MAVLink (`pymavlink`), OpenCV + YOLO ve entegrasyon/failsafe çalışmaları için ekip deposu.

## Klasör Yapısı
- `docs/setup.md` — Ortam sürümleri, kurulum notları, SITL başlatma komutu ve sorun giderme
- `flight_control/` — 01_telemetry.py ve 03_mission.py betikleri
- `vision/` — 3. Hafta: OpenCV + YOLO hedef tespiti ve `(dx, dy)` sapma hesabı
- `integration/` — 4. Hafta: Birleştirilmiş kod, failsafe testleri ve teknik rapor

## Çalıştırma
Kurulum ve SITL başlatma adımları için [`docs/setup.md`](docs/setup.md) dosyasına bakın.
flight_control betiklerini çalıştırmak için: 
1- SITL başlatın
2- Sanal ortamı aktifleştirin ('source .venv/bin/activate')
3- betikleri çalıştırın:
	-- 'python3 flight_control/01_telemetry.py' -- Heartbeat bekleme ve 'GLOBAL_POSITION_INT' üzerinden konum/irtifa çıktısı
	-- 'python3 flight_control/02_mission.py'