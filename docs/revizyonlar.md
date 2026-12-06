# Revizyonlar

## Revizyon 1

- ESP‑01, AMS1117‑3.3 ve BC547 ile 5 V röle sürücüsü.
- ESPHome ile Wi‑Fi, fiziksel anahtar ve şifreli OTA.
- Şema J3 ile ayrı 1 kΩ giriş direncini içerir. PCB dosyasında bu devre için hazır footprint yok. Fiziksel anahtarı TXD ve GND uçlarına dışarıdan bağla.
- PCB versiyonunda ayrıca isteğe bağlı D2/R4 güç göstergesi bulunur. J3 direncinin şemadaki R4 etiketi PCB üzerindeki R4 ile aynı fiziksel parçayı göstermez.
- KiCad 10 DRC’de bir bağlantı raporu ve 17 baskı yazısı uyarısı görünür. Bağlantı raporu AMS1117’nin SOT‑223 merkez padi ile çıkış kulağı arasındadır. Her ikisi VOUT ve parçanın içinde bağlıdır. İki pedi de lehimle.
- Çalışan prototipte Wi‑Fi üzerinden röle aç/kapat ve şifreli OTA doğrulandı. CNC takım yolu kesici çapına, plaka kalınlığına ve iş sıfırına bağlıdır. En dar bakır boşluğu yaklaşık 0,20 mm olduğu için 0,8 mm düz uç bakır izolasyonuna uygun değildir.
