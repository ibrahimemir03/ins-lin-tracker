🩺 Bulut Tabanlı Diyabet Hastası İnsülin Takip Sistemi
Bu proje, diyabet hastalarının gün içinde yaptıkları insülin enjeksiyonlarını tarih, saat ve doz bilgisiyle kaydedebildikleri container-tabanlı bir web uygulamasıdır.
Uygulama;
Flask web framework ile geliştirilmiş,
SQLite veritabanı kullanmakta,
Docker container içinde çalıştırılmak üzere paketlenmiş,
Bulut ortamına taşınmaya uyumlu mimaride tasarlanmıştır.
🎯 Projenin Amacı
Bu sistem ile diyabet hastasının enjeksiyon kayıtlarının:
✔ Düzenli şekilde saklanması
✔ Son 7 gün toplam doz bilgisinin hesaplanması
✔ Veri bütünlüğünün korunması
✔ Bulut ortamında ölçeklenebilir hale getirilmesi
hedeflenmiştir.
🧰 Kullanılan Teknolojiler
Python (Flask)
HTML / Bootstrap
SQLite
Docker
Linux (Container Runtime)
🧱 Sistem Mimarisi
Uygulama 3 ana bileşenden oluşmaktadır:
1️⃣ Flask tabanlı web uygulaması
2️⃣ SQLite veritabanı (insulin.db)
3️⃣ Docker container yapısı
Uygulama, container içinde izole bir ortamda çalışır ve
host makineden bağımsız olarak çalıştırılabilir.
Bu yapı sayesinde proje;
✔ Taşınabilir
✔ Platform bağımsız
✔ Bulut ortamına hızlı şekilde deploy edilebilir
hale gelmiştir.🐳 Docker ile Çalıştırma
Projeyi klonladıktan sonra, terminalde proje klasörüne girin:
docker build -t insulin-tracker .
Container başlatmak için:
docker run -d -p 5001:5001 --name insulin-container insulin-tracker
Container durumunu görüntülemek için:
docker ps
Uygulamaya tarayıcıdan erişim:
http://localhost:5001
☁️ Bulut Ortamına Taşınma (Hedef Mimari)
Uygulama, Google Cloud Platform üzerinde çalışacak şekilde
konteyner tabanlı mimaride tasarlanmıştır.
Planlanan dağıtım:
Compute Engine üzerinde Ubuntu tabanlı bir VM
Docker container içerisinde Flask uygulaması
5001 portu üzerinden dış erişim
Verilerin bulut ortamında saklanması
Bu sayede sistem:
✔ Ölçeklenebilir
✔ Taşınabilir
✔ Platformdan bağımsız
bir yapıya sahiptir.
