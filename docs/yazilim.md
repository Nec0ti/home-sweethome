# Firmware ve Home Assistant

## 1. Firmware dosyalarını oluştur

Python **3.13** ile test edildi. Projeyi GitHub’dan ZIP olarak indirip çıkar. Terminali projenin `firmware` klasöründe aç.

**Windows PowerShell**

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build.py --name oturma-odasi
```

**Linux / macOS**

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build.py --name oturma-odasi
```

İlk derleme araçları internetten indirir. `build/firmware.factory.bin` ilk USB yüklemesi, `build/firmware.ota.bin` ağ üzerinden güncelleme içindir. `secrets.yaml` dosyasını sakla. Aynı cihaza sonraki derlemeleri bu dosyayla yap. İkinci cihaz için yeni bir proje kopyası ve farklı bir cihaz adı kullan.

## 2. ESP‑01’e ilk yükleme

ESP‑01’i röle kartına takmadan **3,3 V lojik seviyeli** USB–UART adaptörüyle programla. Modül için uygun, regüle 3,3 V besleme kullan ve adaptörle GND’yi ortakla. **ESP‑01’in VCC veya sinyal uçlarına 5 V verme.**

| ESP‑01 pini | Bağlantı |
|---|---|
| VCC, EN | Regüle 3,3 V |
| GND | Besleme ve adaptör GND |
| RXD | Adaptör TX |
| TXD | Adaptör RX |
| GPIO0 | Açılış veya reset sırasında geçici GND |
| GPIO2, RST | Serbest durumda HIGH. Modülde pull-up yoksa 10 kΩ ile 3,3 V’a al. |

GPIO0 düşükken modüle güç ver veya RST’yi kısa süre GND’ye çekip bırak. Ardından GPIO0’ı GND’den ayır. Normal açılışta bu pin HIGH olmalı. Modülde GPIO0 pull-up direnci yoksa 10 kΩ ile 3,3 V’a çek. Adaptörün portunu bulmak için sanal ortamın Python yorumlayıcısıyla `python -m serial.tools.list_ports` çalıştır. Aşağıdaki örnekte `COM5` yerine kendi portunu yaz.

```powershell
.\.venv\Scripts\python.exe flash.py COM5
```

Linux örneği `.venv/bin/python flash.py /dev/ttyUSB0`. Araç gerçek flash boyutunu kontrol eder ve yazdığını doğrular. İlk çalıştırmadan önce enerjiyi kesip programlayıcının UART kablolarını ayır. Yeni firmware RXD’yi röle çıkışı, TXD’yi anahtar girişi olarak kullanır. [Espressif seri bağlantı ve açılış bilgileri](https://docs.espressif.com/projects/esptool/en/latest/esp8266/advanced-topics/boot-mode-selection.html)

## 3. Wi‑Fi ve Home Assistant

1. Yazılım açılınca telefonda **oturma-odasi-kurulum** ağına bağlan. Şifre `secrets.yaml` içindeki `hsh_setup_password`. Otomatik açılmazsa telefonda `http://192.168.4.1` adresini aç.
2. Evindeki **2,4 GHz** Wi‑Fi ağını seçip bağlan. Kurulum ağı, ESP ev ağına geçince kapanır. Telefonunu tekrar ev Wi‑Fi ağına bağla.
3. Home Assistant zaten kuruluysa **Ayarlar → Cihazlar ve Hizmetler → Entegrasyon Ekle → ESPHome** yolunu izle. `oturma-odasi.local` veya yönlendiricide görünen cihaz IP’sini kullan. Şifreleme anahtarı `hsh_api_key` satırında.
4. Home Assistant kurulu değilse, Docker Engine ve Docker Compose bulunan bir **Linux** sunucuda [örnek Compose dosyasını](../home-assistant/compose.yaml) kullan. Dosyanın bulunduğu klasörde `docker compose up -d` çalıştır. Tarayıcıdan `http://SUNUCU-IP:8123` adresini açıp ilk hesabı oluştur. [Home Assistant Container kurulumu](https://www.home-assistant.io/installation/linux/)

## 4. OTA ile güncelle

Aynı `secrets.yaml` ile `build.py` komutunu tekrar çalıştır. Ardından Windows’ta aşağıdaki komutu ver. Linux veya macOS’ta Python yolu `.venv/bin/python`.

```powershell
.\.venv\Scripts\python.exe -m esphome upload home-sweethome.yaml --device oturma-odasi.local
```

`.local` çözümlenmezse cihazın IP’sini kullan. OTA sırasında cihaz kısa süre yeniden başlar ve röle kapalı döner. [ESPHome OTA kılavuzu](https://esphome.io/components/ota/esphome/)

Home Assistant'taki **Duvar Anahtarı Etkin** anahtarı fiziksel duvar girişini kalıcı olarak açıp kapatır. Açıkken fiziksel anahtar ve Home Assistant röleyi kontrol eder. Kapalıyken fiziksel anahtarın durumu yok sayılır ve Home Assistant anahtarı kullanılabilir. Seçim ESP üzerinde saklanır.

Duvar anahtarını yalnızca belirli bir süre devre dışı bırakmak için **Duvar Anahtarı Kapalı Kalma Süresi** değerini 1–60 dakika arasında ayarla (varsayılan 5 dakika) ve **Duvar Anahtarını Süreli Devre Dışı Bırak** düğmesine bas. Süre bitince fiziksel giriş tekrar etkinleşir; önceden kapalı olan **Duvar Anahtarı Etkin** ayarı kapalı kalır. Zamanlayıcı sürerken düğmeye yeniden basmak sayacı seçili süreden başlatır. Durumu **Duvar Anahtarı Geçici Olarak Devre Dışı** sensöründen görebilirsin. Bu sayaç cihazın içinde çalışır ve Wi-Fi kesilse de devam eder. Cihaz yeniden başlatılırsa geçici devre dışı bırakma iptal olur.

Sürüm geçmişi GitHub Releases ve `firmware/releases/` altındaki notlarda tutulur.

## Bir şey çalışmazsa

| Belirti | İlk kontrol |
|---|---|
| Programlayıcı ESP’yi görmüyor | Ortak GND, çapraz TX/RX, GPIO0 düşükken reset ve 3,3 V lojik |
| Besleme var ama kart ağa gelmiyor | EN ve RST yaklaşık 3,3 V olmalı. Serbest RST yanlışlıkla GND’ye çekilirse ESP sürekli resette kalır. |
| Wi‑Fi kontrolü var, fiziksel anahtar çalışmıyor | ESP‑01’in TXD pinindeki 1 kΩ seri direnci ve GND’ye giden gerilimsiz kontağı ölç. |
| Yazılım değişiyor ama röle tıklamıyor | Bobinde 5 V, D1 yönü, BC547 pin sırası ve 330 Ω baz direncini kontrol et. |
