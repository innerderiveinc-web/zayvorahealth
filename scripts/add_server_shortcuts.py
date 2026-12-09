import os

with open('services/live_api_server.py') as f:
    text = f.read()

target = '        # Master Medical Treatise & Textbook (The ZAYVORA Doctrine)\n        if path in ("/book", "/doctrine", "/textbook", "/book.html", "/doctrine.html"):'

replacement = '''        # 32 Master Products Presentation
        if path in ("/presentation", "/slides", "/presentation.html", "/portfolio"):
            pres_html = os.path.join(BASE_DIR, "docs", "zayvora_master_products_presentation.html")
            if os.path.exists(pres_html):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
                self.end_headers()
                with open(pres_html, "rb") as f:
                    self.wfile.write(f.read())
                return

        # Master Products Dossier PDF
        if path in ("/dossier.pdf", "/products.pdf", "/dossier-pdf"):
            dossier_pdf = os.path.join(BASE_DIR, "docs", "ZAYVORA_MASTER_PRODUCTS_DOSSIER_2026.pdf")
            if os.path.exists(dossier_pdf):
                self.send_response(200)
                self.send_header("Content-Type", "application/pdf")
                self.send_header("Content-Disposition", "inline; filename=ZAYVORA_MASTER_PRODUCTS_DOSSIER_2026.pdf")
                self.end_headers()
                with open(dossier_pdf, "rb") as f:
                    self.wfile.write(f.read())
                return

        # The ZAYVORA Doctrine PDF
        if path in ("/book.pdf", "/doctrine.pdf", "/textbook.pdf"):
            book_pdf = os.path.join(BASE_DIR, "docs", "THE_ZAYVORA_DOCTRINE_MASTER_BOOK.pdf")
            if os.path.exists(book_pdf):
                self.send_response(200)
                self.send_header("Content-Type", "application/pdf")
                self.send_header("Content-Disposition", "inline; filename=THE_ZAYVORA_DOCTRINE_MASTER_BOOK.pdf")
                self.end_headers()
                with open(book_pdf, "rb") as f:
                    self.wfile.write(f.read())
                return

        # Master Medical Treatise & Textbook (The ZAYVORA Doctrine)
        if path in ("/book", "/doctrine", "/textbook", "/book.html", "/doctrine.html"):'''

if target in text:
    text = text.replace(target, replacement)
    with open('services/live_api_server.py', 'w') as f:
        f.write(text)
    print("Updated services/live_api_server.py with presentation and pdf routes.")
else:
    print("Target pattern not found in live_api_server.py")
