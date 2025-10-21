[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/hZgqM1Y0)

# Assignment 1 – Basic TSP on Random Points

## Objective

    Bu ödevin amacı, graf soyutlaması (graph abstraction) kavramını pekiştirmek,

rastgele örnekler (random instances) oluşturmak,
basit TSP sezgisel algoritmalarını (heuristics) uygulamak
ve sonuçları görselleştirmeyi öğrenmektir.

Bu sayede grafik temsili, algoritma tasarımı ve veri görselleştirme konularında uygulamalı deneyim kazanılır.

## Description

Bu proje, 2 boyutlu uzayda rastgele noktalar üretir ve bu noktaları bir tam (complete) ağırlıklı grafik olarak modeller.
Grafikteki her düğüm (node) bir “şehir”, her kenar (edge) ise şehirler arası Öklid uzaklığını (Euclidean distance) temsil eder.

Ardından, Gezgin Satıcı Problemi (TSP) için basit sezgisel algoritmalar kullanarak yaklaşık (heuristic) bir çözüm elde edilir.

## Technologies Used

| Teknoloji      | Amaç                                |
| -------------- | ----------------------------------- |
| **Python 3**   | Temel programlama dili              |
| **NetworkX**   | Graf yapısı oluşturma ve yönetme    |
| **Matplotlib** | Noktaları ve turları görselleştirme |
| **argparse**   | Komut satırı argümanlarını yönetme  |
| **csv**        | Noktaları dışa aktarma (points.csv) |

## Implemented Heuristics

### 1. Nearest Neighbor (NN)

- Başlangıç düğümünden başlanır.
- Her adımda, mevcut konuma en yakın ziyaret edilmemiş düğüme gidilir.
- Tüm düğümler ziyaret edilene kadar devam eder.
- Tur tamamlandığında başlangıç noktasına geri dönülür.
- Advantage : Basit ve çok hızlıdır (O(n²)).
- Disadvantage : Başlangıç noktasına duyarlıdır. Yerel optimumlara takılabilir (küresel optimumdan uzak sonuç verebilir).

### 2. Greedy Insertion

- Önce iki düğümle küçük bir tur oluşturulur.
- Daha sonra her adımda, mevcut tura eklendiğinde toplam tur uzunluğunu en az artıran düğüm seçilir.
- Tüm düğümler eklenene kadar devam edilir.
- Advantage : Nearest Neighbor’a göre genellikle daha iyi sonuç verir. Daha dengeli tur üretir.
- Disadvantage : Hesaplama maliyeti biraz daha yüksektir (O(n³) civarı).

## Visualization

Turun çıktısı tsp_tour.png dosyasında görselleştirilir.

Grafikte:
🔵 Mavi noktalar şehirleri temsil eder.
🔴 Kırmızı çizgiler gezginin izlediği turu gösterir.
Her düğümün üzerinde indeksi (numarası) yer alır.
Matplotlib kullanılarak turun çizimi yapılır.

- Points.csv Dosyası:
  Program çalıştırıldığında, rastgele üretilen noktalar points.csv dosyasına kaydedilir.

## How to Run

cd hw1-MustafaAyaz713
source venv/bin/active
python tsp_basic.py --n 30 --heuristic nn
python tsp_basic.py --n 30 --heuristic greedy

| Parametre     | Açıklama                                 | Varsayılan |
| ------------- | ---------------------------------------- | ---------- |
| `--n`         | Üretilecek nokta sayısı                  | 20         |
| `--heuristic` | Kullanılacak yöntem (`nn` veya `greedy`) | nn         |
| `--seed`      | Rastgelelik için sabit tohum             | 42         |

## Result

Kod çalıştırıldığında:

- Konsolda kullanılan algoritma, turun uzunluğu ve düğüm sırası yazdırılır.
- tsp_tour.png dosyası oluşturulur.
- points.csv dosyası, üretilen noktaları içerir.

Örnek çıktı:
Heuristic: Nearest Neighbor
Tour Length: 523.47
Tour Order: [0, 3, 7, 2, 1, 5, 4, 6]
Saved: tsp_tour.png and points.csv

##File Structure

hw1-MustafaAyaz713/
├── tsp_basic.py
├── tsp_tour.png
├── points.csv
├── README.md
└── venv/

## Brief review

    Bu ödevde, klasik Gezgin Satıcı Problemi’nin çözümü için tam grafik yapısı oluşturulmuş

ve iki farklı sezgisel (heuristic) yöntem uygulanmıştır.

- Nearest Neighbor yöntemi çok hızlı çalışsa da global optimumdan uzak sonuçlar verebilir.
- Greedy Insertion daha hesaplama yoğun olsa da genellikle daha kısa turlar oluşturur.

## Preparered

- Ad Soyad: Mustafa Ayaz
- Ders: Bilgisayar Oyunlarında Yapay Zeka
- Kurum: Bursa Teknik Üniversitesi
- Tarih: Ekim 2025
