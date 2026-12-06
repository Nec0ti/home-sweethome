# HomeSweetHome · bCNC

- Kart: 42.00 × 42.00 mm. Bakır yukarı, F.Cu üstten görünüm, ayna yok.
- G54 X0/Y0: bitmiş kartın sol alt köşesi. G54 Z0: bakır yüzeyi. Plakayı kenar boşluğuyla yerleştir. Dış kesimde takım merkezi X/Y boyunca -0.40 ile 42.40 mm arasında dolaşır, fiziksel kesici bu sınırların 0.40 mm dışına da ulaşır.
- 01: V uç, 0.05 mm bakır derinliği, en çok 0.15 mm etkin kanal genişliği, 60 mm/dk XY. En dar Gerber boşluğu 0.200 mm. Aynı Z derinliğinde hurda üzerinde kesintisiz, bakırı tamamen ayıran bir kanal açıldığını ve genişliğin 0.15 mm'yi aşmadığını doğrula.
- 02–06: ayrı matkap uçları; 0.75 mm: 3, 0.80 mm: 12, 1.00 mm: 2, 1.20 mm: 4, 1.30 mm: 3. Her uç değişiminde aynı XY'yi koru ve Z0'ı bakırdan yeniden al. NPTH dosyası boş.
- 07: 0.80 mm düz karbürle dış kontur, rampalı giriş, en çok 0,20 mm derinlik adımı, dört adet 3 mm genişliğinde ve yaklaşık 0,50 mm kalınlığında tutucu köprü. Fiziksel takımın kesme boyu plaka kalınlığından uzun olmalı. İş sonunda köprüleri elle ayır.
- Delme ve dış kesim 1.60 mm plaka için. Delme Z-2.10 mm, dış kesim Z-1.75 mm. Delme derinliğinde matkap ucunun konik kısmı için ek pay var. Altına kurban tabla koy. Plaka farklı kalınlıktaysa bu dosyaların Z değerlerini yeniden hesaplat.
- KiCad DRC, U1'in iki ayrı pin 2 pedi arasında bakır yol görmüyor. SOT-223 AMS1117'de VOUT, ortadaki pin ve metal tab üzerinde. İki pedi de lehimle ve 3,3 V'u ESP-01 soketinde ölç.
- Spindle elle açılır. Tüm dosyalar işlenmemiş Z koordinatları içerir. Bakır izolasyonuna aynı kurulumdan alınan bCNC AutoLevel düzeltmesini yalnız bir kez uygula. Başka karta ait probe dosyasını kullanma. Deliği ve dış kesimi başlatmadan önce düzeltme/iş parçası Z referansının kullandığın aletle uyumlu olduğunu doğrula.
- Önce bCNC'de önizle ve spindle kapalı, uç bakır ve kelepçelerden güvenli yükseklikteyken hava provası yap. Programların güvenli geçiş yüksekliği çalışma Z0'ına göre +2 mm'dir. Bu düzleme kelepçe girmemeli.
- SVG: altın renk bakır, turkuaz izolasyon takım merkezi, koyu daireler delikler, kırmızı kesik çizgi dış kesim takım merkezi.
