# archvey.com — site ve blog

- `public/` yayınlanan site (Netlify bu klasörü yayınlar).
- `content/blog/` blog yazıları. Yönetim panelinden (archvey.com/admin) girilir; elle düzenlemeye gerek yok.
- `tools/blog.py` her yayında blog sayfalarını üretir (Netlify `netlify.toml` ile kendisi çalıştırır).
- `public/admin/config.yml` yönetim paneli ayarı. `repo:` satırı GitHub deposunun adıyla doldurulmalı.

Blog sayfaları: Türkçe `blog.html`, İngilizce `en/blog.html`. Bir yazının İngilizce sekmesi boş bırakılırsa yazı yalnızca Türkçe blogda yayınlanır.
