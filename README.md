# Home Sweet Home

**Revizyon 1** · ESP‑01, ESPHome ve Home Assistant ile Wi‑Fi kontrollü röle.

Röleyi telefondan veya fiziksel anahtardan kontrol et. Home Assistant'taki **Duvar Anahtarı Etkin** anahtarı açıkken ikisi de röleyi kontrol eder. İstersen dakika değerini seçip **Duvar Anahtarını Süreli Devre Dışı Bırak** düğmesine bas; süre bitince önceki anahtar ayarı geçerli kalır. Telefon kontrolü bu sırada çalışmayı sürdürür. Güç geldiğinde röle kapalı başlar. İlk kurulum USB–UART üzerinden yapılır, sonraki firmware güncellemeleri şifreli OTA ile gönderilir.

## Firmware sürümleri

En güncel sürüm **1.2.0**. [GitHub sürüm notları ve etiketler](https://github.com/Nec0ti/home-sweethome/releases) firmware değişikliklerini kronolojik gösterir. Önceki 1.0.0, 1.0.1 ve 1.1.0 firmware kaynakları da geriye dönük etiketlenmiştir.

Firmware derlemesi cihaza özel API, OTA ve kurulum Wi-Fi anahtarları içerir. Güvenlik için kişisel `.bin` dosyalarını depoya veya sürüm eklerine yükleme. Her cihaz kendi `firmware/secrets.yaml` dosyasıyla derlenir.

```mermaid
flowchart LR
    HA["Home Assistant"] <-->|Wi-Fi| ESP["ESP-01 / ESPHome"]
    SW["Gerilimsiz anahtar"] -->|"TX / GPIO1"| ESP
    ESP -->|"RX / GPIO3"| K["BC547 ve 5 V röle"]
    K -->|"COM / NO"| LOAD["Düşük voltajlı test yükü"]
```

## Kurulum

1. [Parçaları topla ve kartı kur.](docs/donanim.md)
2. [Firmware’i oluştur, yükle ve Wi‑Fi’a bağla.](docs/yazilim.md)
3. Home Assistant’ta **ESPHome** entegrasyonunu ekle. Cihazı **Home Sweet Home** adıyla ara veya IP adresini gir. Şifreleme anahtarı, kendi derlemenin oluşturduğu `firmware/secrets.yaml` dosyasındaki `hsh_api_key` değeridir. [ESPHome entegrasyonu](https://www.home-assistant.io/integrations/esphome/)
4. Yük bağlamadan önce duvar anahtarını ve Home Assistant’taki **Röle** anahtarını sırayla dene. Röle açıldığında COM ile NO arasında süreklilik gelmeli. Kapatınca süreklilik kesilmeli.

**İlk kurulumu düşük voltajlı DC ile yap. Revizyon 1, şebeke geriliminde kullanım için değerlendirilmemiş bir prototiptir. GPIO1 girişine yalnız gerilimsiz ve şebekeden ayrılmış bir kontak bağlanabilir.**

## Proje dosyaları

| Dosya | İçerik |
|---|---|
| [hardware/rev-1](hardware/rev-1/) | KiCad 10 projesi, özel semboller ve footprint’ler |
| [Şema](docs/homesweethome.svg) | Tarayıcıda açılabilen şema |
| [Gerber ve delik dosyaları](hardware/rev-1/gerber/) | Revizyon 1 PCB dosyasından yeniden üretilen üretim çıktıları |
| [bCNC takım yolları](hardware/rev-1/cnc/OKU.md) | Bakır izolasyonu, delik çaplarına göre delme ve dış kesim |
| [firmware](firmware/) | ESPHome kaynağı, derleme ve ilk yükleme araçları |
| [home-assistant](home-assistant/) | Linux sunucu için örnek Docker Compose kurulumu |

Her cihaz için derleyici yeni bir Wi‑Fi kurulum parolası ve API/OTA anahtarı oluşturur. Derleme sonunda USB için `firmware.factory.bin` ve OTA için `firmware.ota.bin` hazır olur. Bu iki dosya cihaza özel anahtar içerdiği için kendi kopyanda sakla.

Sesli kontrol için röleyi Apple Ev’e **HomeKit Bridge** veya Google Home’a **Home Assistant Link** üzerinden ekleyebilirsin. [Apple Ev ve Siri](https://www.home-assistant.io/integrations/homekit/) · [Google Home](https://www.home-assistant.io/integrations/google_assistant/)

## Revizyonlar

İlk donanım sürümü `hardware/rev-1` altında. Git etiketi ve GitHub sürüm adı `rev-1`. Sonraki donanım revizyonlarında yeni bir klasör ve etiket açıp bu sürümü üretildiği haliyle sakla. [Revizyon notları](docs/revizyonlar.md)
