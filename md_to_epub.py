#!/usr/bin/env python3
import sys
import uuid
import markdown2
from pathlib import Path
from ebooklib import epub


def convert_md_to_epub(input_path, output_path):
	md_file = Path(input_path)
	if not md_file.exists():
		print(f"Erro: Arquivo {input_path} nao encontrado.")
		return

	raw_md = md_file.read_text(encoding="utf-8")
	if not raw_md.strip():
		print(f"Erro: Arquivo {input_path} esta vazio.")
		return

	# 1. Converter Markdown para HTML
	html_content = markdown2.markdown(
		raw_md,
		extras=["fenced-code-blocks", "tables", "break-on-newline"],
	)

	# Evita erro do ebooklib/lxml quando o corpo fica vazio.
	if not html_content.strip():
		html_content = f"<p>{md_file.stem}</p>"

	# 2. CSS para aparencia do EPUB
	css_style = """
body { font-family: Georgia, serif; line-height: 1.6; margin: 20px; }
code { background-color: #f4f4f4; padding: 2px 4px; border-radius: 4px; font-family: monospace; }
pre { background-color: #f4f4f4; padding: 10px; border-radius: 5px; overflow-x: auto; }
table { border-collapse: collapse; width: 100%; margin-bottom: 10px; }
th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
th { background-color: #f2f2f2; }
"""

	# 3. Montar o livro EPUB
	book = epub.EpubBook()
	book.set_identifier(str(uuid.uuid4()))
	book.set_title(md_file.stem)
	book.set_language("pt")

	# Folha de estilo
	nav_css = epub.EpubItem(
		uid="style_default",
		file_name="style/default.css",
		media_type="text/css",
		content=css_style.encode("utf-8"),
	)
	book.add_item(nav_css)

	# Capitulo principal com o conteudo convertido
	chapter = epub.EpubHtml(
		title=md_file.stem,
		file_name="content.xhtml",
		lang="pt",
	)
	# O ebooklib monta o XHTML completo internamente; aqui passamos apenas o corpo.
	chapter.content = html_content
	chapter.add_item(nav_css)
	book.add_item(chapter)

	# Estrutura de navegacao e spine
	book.toc = (epub.Link("content.xhtml", md_file.stem, "content"),)
	book.add_item(epub.EpubNcx())
	book.add_item(epub.EpubNav())
	book.spine = ["nav", chapter]

	# 4. Salvar o EPUB
	epub.write_epub(output_path, book)
	print(f"Sucesso! EPUB gerado em: {output_path}")


if __name__ == "__main__":
	if len(sys.argv) < 2:
		print("Uso: python md_to_epub.py arquivo.md [saida.epub]")
	else:
		in_file = sys.argv[1]
		out_file = sys.argv[2] if len(sys.argv) > 2 else in_file.replace(".md", ".epub")
		convert_md_to_epub(in_file, out_file)
