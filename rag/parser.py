"""
Module pour l'extraction de texte à partir de fichiers PDF
"""
import pdfplumber
import re
from typing import List, Tuple


class PDFParser:
    """Extraction et nettoyage de texte depuis PDF"""
    
    @staticmethod
    def extract_text(pdf_path: str) -> str:
        """
        Extrait le texte d'un fichier PDF
        
        Args:
            pdf_path: Chemin du fichier PDF
            
        Returns:
            Texte extrait et nettoyé
        """
        text = ""
        pages_count = 0
        pages_with_text = 0
        
        print(f"[PARSER] Ouverture du PDF: {pdf_path}")
        
        try:
            with pdfplumber.open(pdf_path) as pdf:
                pages_count = len(pdf.pages)
                print(f"[PARSER] Nombre de pages: {pages_count}")
                
                for page_num, page in enumerate(pdf.pages, 1):
                    try:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
                            pages_with_text += 1
                            print(f"[PARSER] Page {page_num}: {len(page_text)} caractères")
                        else:
                            print(f"[PARSER] Page {page_num}: Aucun texte extrait")
                    except Exception as page_error:
                        print(f"[PARSER] Erreur page {page_num}: {str(page_error)}")
                        continue
        except Exception as e:
            error_type = type(e).__name__
            raise Exception(f"Erreur lors de la lecture du PDF ({error_type}): {str(e)}")
        
        print(f"[PARSER] Total: {len(text)} caractères, {pages_with_text}/{pages_count} pages avec texte")
        
        if len(text.strip()) == 0:
            raise Exception(
                f"❌ PDF sans texte extractible (probablement un scan ou PDF protégé). "
                f"Pages: {pages_count}, Texte: {len(text)} chars. "
                f"Veuillez utiliser un PDF avec du texte sélectionnable."
            )
        
        return PDFParser._clean_text(text)
    
    @staticmethod
    def _clean_text(text: str) -> str:
        """
        Nettoie le texte extrait
        
        Args:
            text: Texte brut
            
        Returns:
            Texte nettoyé
        """
        # Supprime espaces multiples
        text = re.sub(r'\s+', ' ', text)
        # Supprime tirets excessifs
        text = re.sub(r'-{3,}', '--', text)
        # Normalise retours à la ligne
        text = text.strip()
        return text
    
    @staticmethod
    def extract_metadata(text: str) -> dict:
        """
        Extrait métadonnées basiques du contrat
        
        Args:
            text: Texte du contrat
            
        Returns:
            Dictionnaire avec métadonnées
        """
        metadata = {
            "has_garantie": bool(re.search(r'garantie', text, re.IGNORECASE)),
            "has_exclusion": bool(re.search(r'exclusion', text, re.IGNORECASE)),
            "has_franchise": bool(re.search(r'franchise', text, re.IGNORECASE)),
            "text_length": len(text),
            "page_count": len(text) // 3000  # Approximation
        }
        return metadata
