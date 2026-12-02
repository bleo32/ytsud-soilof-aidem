"""Copertine v2 del 02/12/2026 (correzioni dopo la verifica indipendente). Coordinate controllate a vista.
Uso: python3 tools/copertine_2026-12-02.py (dalla radice del repository)."""
import sys
from PIL import Image
sys.path.insert(0, 'tools')
from copertina import cover

R = 'posts/'

# 010 Esiodo: gancio "Long before apps" (prima "Before calendars", impreciso)
cover(R+'2026-12-04-1730-010/source-scan.jpg', (100, 0, 1340, 1550),
      ["Long before apps,", "Greek farmers", "read the stars."], 'HESIOD · GREECE · c. 700 BC',
      R+'2026-12-04-1730-010/slide-01-cover2.jpg',
      [(455, 238, 1300, 298), (530, 313, 665, 367), (455, 393, 1300, 457), (530, 458, 665, 507)], 700)

# 008 Hyakunin isshu: etichetta con la data della poesia; riquadro fino al fondo delle colonne.
# cover4: gancio senza superlativo non verificabile (prima "Japan’s favourite poetry book")
cover(R+'2026-12-03-1730-008/source-page.jpg', (5300, 250, 7600, 3125),
      ["A classic Japanese", "anthology opens", "in a rice field."], 'EMPEROR TENJI · JAPAN · 7TH CENTURY',
      R+'2026-12-03-1730-008/slide-01-cover4.jpg', [(6575, 590, 7140, 1300)], 700)

# 016 Timbuctù: la pagina si taglia a y 1035, prima delle righe "schiave & schiavi" e del paragrafo "Cabra Città"
src = '/tmp/016-cover-src.jpg'
Image.open(R+'2026-12-06-1730-016/source-page.jpg').crop((0, 0, 3344, 1035)).save(src, quality=95)
cover(src, (300, 440, 1014, 1333),
      ["In Timbuktu, c. 1510,", "the best business", "was… books."], 'LEO AFRICANUS · TIMBUKTU · 1526',
      R+'2026-12-06-1730-016/slide-01-cover3.jpg',  # cover3: etichetta con la data del testo (decisione utente 02/12)
      [(500, 598, 1014, 660), (300, 660, 1014, 722), (300, 722, 490, 782)], 780)

# 015 Gerard: le coordinate della copertina (01/12 sera) non sono state registrate.
