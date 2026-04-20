# ✅ SOLUTION OCR - 2 OPTIONS SIMPLES

## 🎯 Votre situation
Le fichier **AUTO-CABLES_RC.pdf** est un scan/image. Installation locale d'OCR bloquée par permissions Windows.

---

## ✅ OPTION 1: Service OCR En Ligne (⭐ RAPIDE & GRATUIT)

**Pas d'installation requise, aucun problème de permission!**

### Étapes:

1. **Visitez:** https://ocr.space/
2. **Téléchargez** votre PDF: `AUTO-CABLES_RC.pdf`
3. **Sélectionnez:** Langue = Français (FR)
4. **Cliquez:** "Free OCR"
5. **Téléchargez** le PDF résultat avec texte extractible
6. **Retéléchargez** dans l'application RAG

**Temps:** 1-2 minutes
**Coût:** GRATUIT
**Résultat:** PDF convertien PDF textuel ✓

---

## ✅ OPTION 2: Google Drive (Gratuit & Facile)

### Étapes:

1. **Ouvrez:** https://drive.google.com
2. **Téléchargez** `AUTO-CABLES_RC.pdf`
3. **Clic droit** → "Ouvrir avec" → "Google Documents"
4. **Attendez** (5-10 secondes) que Google reconnaisse le texte
5. **Clic droit** → "Télécharger" → "PDF (.pdf)"
6. **Retéléchargez** le PDF converti dans l'app RAG

**Temps:** 1-2 minutes
**Coût:** GRATUIT
**Résultat:** PDF avec texte OCR ✓

---

## ✅ OPTION 3: Microsoft OneNote (Gratuit si vous avez Outlook)

1. **Ouvrez:** https://onenote.com
2. **Insérez** le PDF
3. **Clic droit** → "Copy text from this image"
4. **Collez** le texte dans un document
5. **Convertissez** en PDF

---

## ✅ OPTION 4: Installation Docker (Avancé)

Si vous avez Docker installé:

```bash
# Créer un conteneur avec Tesseract
docker run --rm -v $(pwd):/data tesseractshadow/tesseract:latest \
  tesseract /data/AUTO-CABLES_RC.pdf /data/AUTO-CABLES_RC -pdf

# Résultat: AUTO-CABLES_RC.pdf avec texte
```

---

## 📝 APRÈS CONVERSION

Une fois le PDF convertié (Étape 1-3):

1. **Conservez** le PDF converti (ex: `AUTO-CABLES_RC-OCR.pdf`)
2. **Téléchargez-le** dans l'application RAG:
   ```
   http://localhost:8000
   ```
3. **Testez** avec une question!

---

## 🚀 EXEMPLE DE TEST

Après l'upload, testez:

```
Question: "Quelles sont les principales couvertures?"
Question: "Quel est le montant de franchise?"
Question: "Quelle est la période de couverture?"
```

---

## 🔧 OPTION 5: Installation Corrigée (Si vous voulez l'OCR local)

Le problème d'installation: Permissions Windows sur cv2.pyd

**Solution:**
```bash
# Fermer tous les programmes Python
# Puis relancer avec:
python -m pip install --user --force-reinstall easyocr
```

Puis:
```bash
python ocr_convert_easy.py AUTO-CABLES_RC.pdf -o AUTO-CABLES_RC_OCR.txt
```

---

## 💡 RECOMMANDATION

**OPTION 1 ou OPTION 2** = Plus rapide, zéro installation, zéro problème.

Convertissez votre PDF en 2 minutes, puis testez l'app!

---

## ❓ Questions?

Les services OCR en ligne sont parfaitement sécurisés et gratuits pour votre contrat.

**C'est quel service que vous préférez?**

