# Tauon Music Box — %100 Türkçe Dil Paketi

[Tauon Music Box](https://github.com/Taiko2k/Tauon) **v15.2.0** için hazırlanmış, **hiçbir kod/özellik dosyasına dokunmadan** çalışan **%100 Türkçe** (`tr`) dil paketidir.

Resmî çeviri kataloğu bu sürümde 239 metin (%9,5) içerirken, bu paket **2.542/2.542 (%100)** arayüz metnini kapsar ve birebir çeviriler yerine müzik uygulamalarında (Spotify, Apple Music, VLC vb.) alışık olunan doğal Türkçe terimleri kullanır.

---

## Öne Çıkan Özellikler

- **%100 Kapsam:** `2.542` arayüz metninin tamamı (menüler, ayarlar, temalar, düzen bileşenleri, etiket düzenleyici, hata/bilgi mesajları, ipuçları ve dinamik tablo etiketleri dahil).
- **Kod Değişikliği Yok:** Yalnızca standart `gettext` dil dosyalarını (`tauon.po` ve `tauon.mo`) içerir. Uygulamanın `.py`, `.exe`, `.dll` veya yapılandırma dosyalarına dokunulmaz.
- **Doğal Müzik Uygulaması Dili:**

| İngilizce | Kullanılan Türkçe |
| --- | --- |
| Playlist | Çalma Listesi |
| Track | Parça |
| Queue / Add to Queue | Sıra / Sıraya Ekle |
| Shuffle | Karıştır |
| Repeat | Tekrarla |
| Gapless Playback | Aralıksız Çalma |
| Crossfade | Yumuşak Geçiş |
| Lyrics / Synced Lyrics | Şarkı Sözleri / Eşzamanlı Şarkı Sözleri |
| Equalizer | Ekolayzer |
| Library | Kitaplık |
| Album Art | Albüm Kapağı |
| Auto / Automatic | Otomatik |

- **Doğrulanmış Kalite:** Tüm `%s`, `%d`, `{N}`, `{T}` vb. yer tutucular, satır sonları, UTF-8 karakter kodlaması ve `gettext` geri dönüş (round-trip) testleri 0 hata ile doğrulanmıştır.

---

## Kurulum

> Kurulumdan önce **Tauon Music Box** açıksa kapatın, işlem bittikten sonra yeniden açın.

### Windows (Otomatik — PowerShell Betiği)

Depoyu indirdikten sonra klasör içinde PowerShell açıp çalıştırın:

```powershell
# Tauon klasörünü otomatik bulmaya çalışır:
.\install-windows.ps1

# Veya kurulu olduğu yolu doğrudan belirtin:
.\install-windows.ps1 -TauonPath "C:\Program Files\TauonMusicBox"
```

Betik mevcut `tauon.mo` dosyasını `tauon.mo.bak` olarak yedekler ve yalnızca yeni `tauon.po` ile `tauon.mo` dosyalarını kopyalar.

### Windows (Manuel — Taşınabilir veya Kurulumlu)

[Releases](../../releases) sayfasından `tauon.mo` (ve isterseniz kaynak `tauon.po`) dosyasını indirin ve Tauon kurulum klasörünüzdeki şu dizine kopyalayıp mevcut dosyanın üzerine yazın:

```text
<TauonMusicBox>\_internal\python\site-packages\tauon\locale\tr\LC_MESSAGES\
```

### Linux (Yerel Kurulum ve Flatpak)

- **Yerel Python / paket kurulumu:** `tauon` paketinin `locale/tr/LC_MESSAGES/` dizinine `tauon.mo` dosyasını kopyalayın (genellikle `/usr/share/locale/tr/LC_MESSAGES/tauon.mo` veya Python `site-packages/tauon/locale/tr/LC_MESSAGES/`).
- **Flatpak:** İlgili Flatpak locale uzantısının/uygulamanın `locale/tr/LC_MESSAGES/tauon.mo` konumuna yerleştirilebilir.

### macOS

Uygulama paketi içindeki `tauon/locale/tr/LC_MESSAGES/` dizinine `tauon.mo` dosyasını kopyalayın.

---

## Dil Seçimi (Sistem Dili Türkçe Değilse)

Windows/Linux/macOS sistem diliniz Türkçe ise Tauon (`display-language = "auto"`) paketi otomatik yükler. Farklı bir sistem dilinde Türkçeyi zorlamak için `tauon.conf` dosyanızdaki şu satırı düzenleyin:

```ini
display-language = "tr"
```

---

## Katkıda Bulunma ve Yeniden Derleme

Bir çeviri hatası, eksik yeni sürüm metni veya daha doğal bir karşılık öneriniz varsa [Issues](../../issues) açabilir ya da `locale/tr/LC_MESSAGES/tauon.po` dosyasını düzenleyip Pull Request gönderebilirsiniz.

Ek bir araç (`msgfmt` vb.) kurmadan yalnızca Python 3 ile `.mo` dosyasını yeniden derlemek ve doğrulamak için:

```bash
python scripts/compile_mo.py
```

---

## English Summary

This repository provides a **100% Turkish (`tr`) language pack** for **[Tauon Music Box](https://github.com/Taiko2k/Tauon) v15.2.0** — covering all **2,542/2,542** translatable strings (up from 239 / 9.5% in the bundled catalog) with natural, music-app-standard Turkish terminology and **zero code modifications**.

- **Install on Windows:** Run `.\install-windows.ps1` (or pass `-TauonPath "<path>"`), or manually copy `locale/tr/LC_MESSAGES/tauon.mo` into `<TauonMusicBox>\_internal\python\site-packages\tauon\locale\tr\LC_MESSAGES\`.
- **Rebuild `.mo` from `.po`:** `python scripts/compile_mo.py` (pure Python 3, zero external dependencies).
- **Force Turkish:** Set `display-language = "tr"` in `tauon.conf` if your OS display language is not Turkish.

---

## Teşekkür ve Lisans

- Bu dil paketi, harika açık kaynak müzik çalar [Tauon Music Box](https://github.com/Taiko2k/Tauon) projesine topluluk katkısı olarak hazırlanmıştır.
- [Tauon Music Box](https://github.com/Taiko2k/Tauon) ile uyumlu olarak **GNU GPL v3.0** lisansı altında paylaşılmaktadır. Ayrıntılar için [LICENSE](LICENSE) dosyasına bakın.
