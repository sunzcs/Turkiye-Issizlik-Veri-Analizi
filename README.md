# Türkiye İşsizlik Analizi (2014-2025)

Bu proje, Türkiye'deki işsizlik oranlarının yıllar içerisindeki değişimini
kadın ve erkek işsizlikleri açısından inceleyen başlangıç seviyesinde bir veri
analizi portföy çalışmasıdır.

## Araştırma Sorusu

> Türkiye'de işsizlik oranları yıllar içerisinde nasıl değişti ve kadınlar ile
> erkekler arasındaki işsizlik farkı nasıl şekillendi?

## Yönetici Özeti

- Genel işsizlik oranı 2019’da %13,7 ile en yüksek, 2025’te %8,3 ile en düşük seviyede görülmüştür.
- Kadın işsizlik oranı incelenen her yıl erkek oranından daha yüksektir.
- Kadın-erkek işsizlik farkı tüm dönemde ortalama 3,98 yüzde puan olarak hesaplanmıştır.
- 2014-2020 döneminde genel işsizlik ortalaması %11,39 iken 2021-2025 döneminde %9,76’dır.
- 2021’den itibaren TÜİK’in işgücü anketi tanımı, kapsamı ve tasarımı değiştiği için dönemler doğrudan tek seri olarak yorumlanmamalıdır.

## Veri Kaynağı

- Kurum: Türkiye İstatistik Kurumu (TÜİK)
- Verinin Açıklayıcı Kaynağı: İstatistiklerle Kadın 2025, Tablo 6.1
- Resmî veri kapısı: https://data.tuik.gov.tr/
- Proje dosyası: `data/turkiye_issizlik_oranlari_2014_2025.csv`

Veri seti 2014-2025 yıllarını, genel, erkek ve kadın işsizlik oranlarını ve
2021’deki yöntem değişikliğine ilişkin açıklama alanını içerir. Orijinal CSV
dosyası bu projede değiştirilmeden korunmuştur.

## Temel Bulgular

- 2014-2025 genel işsizlik ortalaması %10,71, medyanı %10,65'tir.
- En yüksek genel işsizlik 2019’da %13,7 olarak hesaplanmıştır.
- En düşük genel işsizlik 2025’te %8,3 olarak hesaplanmıştır.
- Kadın-erkek farkı en yüksek 2023’te 4,9; en düşük 2020’de 2,4 yüzde puan olarak bulunmuştur.
- Yıllık hesaplamalar 2021 kırılmasını açıkça göstermektedir; dönemler ayrı incelenmelidir.

Bu sonuçlar yalnızca betimleyici istatistiklerdir. Nedensel ilişki veya politika etkisi kurulamaz.

## Grafikler

### Yıllara Göre Türkiye İşsizlik Oranı

![Yıllara Göre Türkiye İşsizlik Oranı](reports/figures/01_yillara_gore_genel_issizlik.png)

### Kadın ve Erkek İşsizlik Oranlarının Karşılaştırılması

![Kadın ve Erkek İşsizlik Oranlarının Karşılaştırılması](reports/figures/02_kadin_erkek_issizlik_karsilastirmasi.png)

### Kadın ve Erkek İşsizlik Oranı Arasındaki Fark

![Kadın ve Erkek İşsizlik Oranı Arasındaki Fark](reports/figures/03_kadin_erkek_issizlik_farki.png)

## Veri Temizleme Süreci

Veri kalitesini kontrol etmek için şunlar incelenmiştir:

- Eksik değerler
- Kopya satırlar
- Veri türleri
- Sütun adları ve sırası
- Yılların artan sırada olup olmadığı
- İşsizlik yüzdelerinin 0-100 aralığında olup olmadığı

Veri setinde eksik gözlem veya kopya satır bulunmamıştır. Açıklama sütunundaki
boşlukların 2021 dışındaki satırlara ait olması beklenen yöntem açıklama alanına
bağlıdır. Geçerli veriler silinmemiş, yalnızca bellek içi kopyada tür dönüştürme
ve yıllara göre sıralama yapılmıştır.

## Kullanılan Teknolojiler

- Python 3.12+
- uv
- pandas
- Jupyter Notebook
- Streamlit
- matplotlib
- seaborn
- Git

## Proje Klasör Yapısı

```text
turkey-unemployment-analysis/
├── data/
├── notebooks/
├── src/
├── app.py
├── reports/
│   └── figures/
├── README.md
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── LICENSE
```

## Kurulum Talimatları

1. Python 3.12 veya daha yeni sürümü yükleyin.
2. uv araçını yükleyin.
3. Proje klasöründe sanal ortamı oluşturup bağımlılıkları kurun:

```bash
uv sync
```

Alternatif olarak `requirements.txt` ile kurulum yapılabilir:

```bash
python -m pip install -r requirements.txt
```

## Notebook’u Çalıştırma

Proje kökündeyken Jupyter'i başlatın:

```bash
uv run jupyter notebook
```

Ardından `notebooks/unemployment_analysis.ipynb` dosyasını açıp hücreleri
baştan sona çalıştırabilirsiniz. Görsel dosyaları üretmek için:

```bash
uv run python src/create_visualizations.py
```

## Streamlit Dashboard

Proje kök dizininde dashboard'u yerel olarak başlatın:

```bash
uv sync
uv run streamlit run app.py
```

Dashboard'da yıl aralığı filtrelenebilir; genel, kadın ve erkek işsizlik
oranları, kadın-erkek farkı ve dönem ortalamaları görüntülenebilir.

### Streamlit Community Cloud'da yayımlama

1. Proje değişikliklerini GitHub deposuna gönderin.
2. [Streamlit Community Cloud](https://share.streamlit.io/) hesabınıza GitHub ile giriş yapın.
3. **Create app** seçeneğinde bu depoyu, yayımlamak istediğiniz dalı ve ana dosya olarak `app.py` dosyasını belirtin.
4. Python sürümü olarak `3.12` seçip **Deploy** düğmesine basın.

Uygulama bağımlılıkları kök dizindeki `uv.lock` ve `requirements.txt` dosyalarında
tanımlıdır. Yayımlama tamamlandığında Streamlit paylaşılabilir bir uygulama
bağlantısı oluşturur.

## Sınırlılıklar

TÜİK 2021 yılı itibarıyla işgücü istatistiklerinin tanımını, kapsamını ve anket
tasarımını değiştirmiştir. Bu değişim, 2021 öncesi ve sonrası dönemlerin
doğrudan karşılaştırılmasına engel olabilir. Bu projede dönemler ayrı
istatistiklerle ve grafiklerde kesikli yöntem çizgisiyle gösterilmektedir.

Veri seti yalnızca 12 gözlem içerir. Küçük örneklem ve kesit niteliğindeki
veriler nedeniyle korelasyon, nedensellik veya ekonomik politika etkisi
çıkarımı yapılmamaktadır.

## Lisans ve Kaynak Gösterimi

Bu projenin kaynak kodu MIT Lisansı ile yayımlanmaktadır. Veri kaynağı TÜİK
olarak belirtilmelidir. Veri setinde gözlem değeri veya kaynak bilgisi
değiştirilmemiştir.
