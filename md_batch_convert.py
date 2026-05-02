#!/usr/bin/env python3
import argparse
from pathlib import Path

from md_to_epub import convert_md_to_epub
from md_to_pdf import convert_md_to_pdf


def convert_folder(folder_path, generate_pdf=True, generate_epub=True):
	folder = Path(folder_path)
	if not folder.exists() or not folder.is_dir():
		print(f"Erro: Pasta {folder_path} nao encontrada.")
		return 1

	md_files = sorted(folder.glob("*.md"))
	if not md_files:
		print(f"Nenhum arquivo .md encontrado em: {folder}")
		return 0

	print(f"Encontrados {len(md_files)} arquivo(s) .md em: {folder}")

	for md_file in md_files:
		if generate_pdf:
			convert_md_to_pdf(str(md_file), str(md_file.with_suffix(".pdf")))
		if generate_epub:
			convert_md_to_epub(str(md_file), str(md_file.with_suffix(".epub")))

	print("Conversao em lote finalizada.")
	return 0


if __name__ == "__main__":
	parser = argparse.ArgumentParser(
		description=(
			"Converte todos os arquivos .md de uma pasta para PDF e/ou EPUB "
			"com o mesmo nome-base."
		)
	)
	parser.add_argument("pasta", help="Pasta contendo arquivos .md")
	parser.add_argument(
		"--pdf",
		action="store_true",
		help="Gerar apenas arquivos PDF",
	)
	parser.add_argument(
		"--epub",
		action="store_true",
		help="Gerar apenas arquivos EPUB",
	)

	args = parser.parse_args()

	# Sem flags, gera os dois formatos.
	generate_pdf = args.pdf or not (args.pdf or args.epub)
	generate_epub = args.epub or not (args.pdf or args.epub)

	raise SystemExit(convert_folder(args.pasta, generate_pdf, generate_epub))