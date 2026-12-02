# Certificat d'authenticité

Certificat d'authenticité pour les sculptures de Philip Hanquet.

- `Certificat_authenticite_Philip_Hanquet.pdf` : certificat prêt à imprimer (A4 portrait, contenu sur la demi-page supérieure).
- `logo-philip-hanquet.png` : logo nettoyé et recadré, utilisé dans le certificat.
- `make_certificat.py` : script Python qui régénère le PDF (nécessite `reportlab`). Le script utilise la police **Calibri** : sur Windows il la trouve automatiquement dans `C:\Windows\Fonts`, sinon il bascule sur Helvetica.

Pour régénérer le PDF après modification :

```bash
pip install reportlab
python3 make_certificat.py
```
