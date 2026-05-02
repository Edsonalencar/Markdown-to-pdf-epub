#!/usr/bin/env python3
import sys
import markdown2
from weasyprint import HTML
from pathlib import Path


def convert_md_to_pdf(input_path, output_path):
	md_file = Path(input_path)
	if not md_file.exists():
		print(f"Erro: Arquivo {input_path} nao encontrado.")
		return

	raw_md = md_file.read_text(encoding="utf-8")
	if not raw_md.strip():
		print(f"Erro: Arquivo {input_path} esta vazio.")
		return

	# 1. Converter Markdown para HTML
	# O extra 'fenced-code-blocks' permite blocos de codigo com ```
	# O extra 'tables' permite suporte a tabelas markdown
	html_content = markdown2.markdown(
		raw_md,
		extras=["fenced-code-blocks", "tables", "break-on-newline"],
	)

	# Garante corpo minimo caso a conversao retorne vazio.
	if not html_content.strip():
		html_content = f"<p>{md_file.stem}</p>"

	# 2. Adicionar um CSS basico para melhorar a aparencia do PDF
	css_style = """
	<style>
		body { font-family: 'DejaVu Sans', sans-serif; line-height: 1.6; padding: 20px; }
		code {
			background-color: #f4f4f4;
			padding: 2px 4px;
			border-radius: 4px;
			overflow-wrap: anywhere;
			word-break: break-word;
		}
		pre {
			background-color: #f4f4f4;
			padding: 10px;
			border-radius: 5px;
			max-width: 100%;
			box-sizing: border-box;
			white-space: pre-wrap;
			overflow-wrap: anywhere;
			word-break: break-word;
		}
		pre code {
			white-space: inherit;
		}
		table { border-collapse: collapse; width: 100%; margin-bottom: 10px; }
		th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
		th { background-color: #f2f2f2; }
	</style>
	"""

	full_html = f"<html><head><meta charset='UTF-8'>{css_style}</head><body>{html_content}</body></html>"

	# 3. Gerar o PDF
	HTML(string=full_html).write_pdf(output_path)
	print(f"Sucesso! PDF gerado em: {output_path}")


if __name__ == "__main__":
	if len(sys.argv) < 2:
		print("Uso: python script.py arquivo.md [saida.pdf]")
	else:
		in_file = sys.argv[1]
		out_file = sys.argv[2] if len(sys.argv) > 2 else in_file.replace(".md", ".pdf")
		convert_md_to_pdf(in_file, out_file)
