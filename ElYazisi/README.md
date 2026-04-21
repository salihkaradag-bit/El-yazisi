# El Yazisi - Akilli Tahta (El Hareketi ile Cizim)

Bu proje kamerayi kullanarak el hareketleriyle ekrana cizim yapmanizi saglar.

## Gereksinimler

- Windows 10/11
- Python 3.10+ (onerilen: Python 3.10 veya 3.11)
- Calisan bir web kamera

## Kurulum (Sirasiyla)

### 1) Python kurulu mu kontrol et

CMD veya PowerShell'de:

```bash
python --version
```

Python kurulu degilse once Python kurup tekrar deneyin.

### 2) Proje klasorune gir

```bash
cd
```

### 3) Gerekli kutuphaneleri yukle

Bu projede gerekli 3 paket:

- opencv-python
- mediapipe
- numpy

Kurulum komutu:

```bash
pip install opencv-python mediapipe numpy
```

## Calistirma

### Secenek A - Python dosyasi ile

```bash
python akilli_tahta.py
```

### Secenek B - Hazir .bat dosyasi ile

Klasordeki `Calistir_Akilli_Tahta.bat` dosyasina cift tiklayarak da calistirabilirsiniz.

## Kullanim

- Isaret + Orta parmak acik: YAZ
- Yumruk: SILGI
- Bas + Serce parmak acik: TUVALI TEMIZLE
- El salla: KAYDET
- `q`: Cikis
- `s`: Manuel kaydet
- `c`: Manuel temizle

## Not

Kaydedilen not goruntuleri proje klasorune `not_YYYYMMDD_HHMMSS.png` formatinda kaydedilir.
