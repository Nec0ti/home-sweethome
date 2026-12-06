# Revizyon 1 donanım kurulumu

## Parça listesi

| Referans | Adet | Parça |
|---|---:|---|
| U2 | 1 | ESP‑01 veya ESP‑01S, **en az 1 MB flash** ve uygun soket |
| U1 | 1 | AMS1117‑3.3, SOT‑223 |
| Q1 | 1 | BC547, TO‑92 |
| K1 | 1 | JY3FF‑S‑DC5V‑C, 5 V bobinli SPDT röle |
| D1 | 1 | SMA pakette 1N4007 eşdeğeri M7 |
| R1, R2, R3 | 3 | Sırayla 330 Ω, 1 kΩ ve 10 kΩ |
| C1, C2, C3 | 3 | 10 µF / 16 V, 100 nF seramik ve 220 µF / 6,3 V |
| SW1 | 1 | Anlık, normalde açık reset düğmesi |
| J1, J2 | 2 | İki uçlu, 2,54 mm klemens |
| J3 hattı | 1 | Gerilimsiz, kalıcı konumlu anahtar ve **ayrı 1 kΩ seri direnç** |
| Besleme | 1 | Regüle 5 V DC, örneğin 1 A |

PCB üzerindeki D2 ve yanındaki R4, isteğe bağlı 3,3 V güç göstergesidir. Bu iki parçayı boş bırakarak röleyi kurabilirsin. İstersen D2 için bir 0805 LED ve ona uygun seri direnç kullan. Şemada J3 ile birlikte kullanılan **R4** etiketi ise fiziksel anahtarın 1 kΩ direncini gösterir. O direnç PCB üzerindeki LED direncinden ayrıdır ve dış bağlantıya eklenir.

## Lehimleme ve kontrol

1. [KiCad projesini](../hardware/rev-1/homesweethome.kicad_pro) aç. Parça yönleri için [şemayı](homesweethome.svg) ve kart üzerindeki pad tanımlarını birlikte kullan. CNC ile yapacaksan önce [uç, sıfır ve derinlik notlarını](../hardware/rev-1/cnc/OKU.md) oku. Farklı kesiciler için takım yolunu yeniden üret.
2. D1’in çizgili ucu **+5 V**, diğer ucu BC547’nin kolektörü tarafında. C1’in artısı **+5 V**, C3’ün artısı **3,3 V** tarafında. Elektrolitik C3’ün ESR değeri kullandığın AMS1117 üreticisinin şartlarına uymalı.
3. ESP‑01 ve yük takılı değilken **J1 pin 2’ye +5 V**, **pin 1’e GND** bağla. ESP soketinin U2.8 VCC pimi ile U2.1 GND arasında yaklaşık **3,3 V** ölç.
4. U2.7 RST, düğme serbestken **3,3 V**, basılıyken **0 V** olmalı. R2, RST’yi **3,3 V’a** çeker. U2.6 EN yaklaşık 3,3 V olmalı. Normal açılış için GPIO0 ve GPIO2 HIGH olmalı.
5. Beslemeyi kes. Yazılım yüklenmiş ESP‑01’i GND ve VCC pinleri hizalanacak şekilde sokete tak.

BC547’yi lehimlemeden önce elindeki parçanın pin sırasını veri sayfasından doğrula. Şemadaki sırada pin 1 kolektör, pin 2 baz, pin 3 emitördür. AMS1117’nin merkez çıkış bacağı ve soğutucu kulağı ikisi de VOUT’tur. Revizyon 1 kartında aralarındaki elektriksel bağlantı parçanın kendisinden sağlandığı için iki pedi de lehimle. [BC547 veri sayfası](https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf) · [AMS1117 veri sayfası](https://www.bdtic.com/datasheet/AMS/AMS1117.pdf)

## Anahtar bağlantısı

```text
U2 TXD, pin 5 (GPIO1) ─── 1 kΩ ─── anahtar ─── GND
```

Bu bağlantı kart dışından yapılır. Anahtarın iki ucu da şebekeden ayrılmış olmalı. Seri direnç, TX’in açılış bildirimi gönderdiği kısa süre boyunca akımı sınırlar. Anahtarın her iki kenarında da 50 ms filtre uygulanır. Açılıştaki ilk konum röleyi tetiklemez. [ESP8266 açılış davranışı](https://docs.espressif.com/projects/esptool/en/latest/esp8266/advanced-topics/boot-mode-selection.html)

## Düşük voltajlı yük testi

J2’nin birinci pini COM, ikinci pini NO. Kart açıkken ve J2’de harici besleme yokken, multimetreyi süreklilik moduna al. Röle açıldığında iki uç birleşmeli, kapandığında ayrılmalı. Ardından uygun bir düşük voltajlı test yükünü kendi beslemesiyle seri bağla. Klemens ve PCB yolları için doğrulanmamış akım değerlerini rölenin üzerindeki azami kontakt değerinden çıkarma.
